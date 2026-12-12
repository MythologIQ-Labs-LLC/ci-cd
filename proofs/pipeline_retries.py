#!/usr/bin/env python3
"""R08: retries, aggregation and duplicate effects in a small pipeline DAG.

A constructed pipeline (build, three tests, an aggregating gate, one effectful
publish) runs on a runner pool under scripted attempt outcomes. Policies differ
only in what they retry and whether publish carries an idempotency key. Every
row records its full trace. Durations are virtual minutes; nothing here is a
measured runner time.
"""
import json
import sys

DURATION = {"build": 4, "test-a": 6, "test-b": 6, "test-c": 6, "publish": 2}
TESTS = ("test-a", "test-b", "test-c")
ORDER = ("build",) + TESTS + ("publish",)
BUDGET = 3
POLICIES = ("none", "blind", "classified", "classified-idempotent", "review")
ROUTES = {"parallel": 3, "serial": 1}

# name: (defective, scripted outcomes per job; unspecified jobs always succeed)
SCENARIOS = {
    "S1-clean": (False, {}),
    "S2-transient": (False, {"test-b": ["transient", "success"]}),
    "S3-flaky-defect": (True, {"test-c": ["assertion", "success"]}),
    "S4-deterministic-defect": (True, {"test-c": ["assertion"] * 4}),
    "S5-outage": (False, {"test-a": ["transient"] * 4}),
    "S6-lost-ack": (False, {"publish": ["lost-ack", "success"]}),
    "S7-misreported-defect": (True, {"test-c": ["transient", "success"]}),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def retryable(policy, outcome, defect):
    if policy == "none" or outcome == "success":
        return False
    if policy == "blind":
        return True
    if outcome == "assertion":
        return defect == "retry_assertion"
    return outcome in ("transient", "lost-ack")


def aggregate(status, retried, policy, defect):
    """Gate verdict from final test statuses. Returns pass, fail or hold."""
    finals = [status[t] for t in TESTS]
    if defect == "unfinished_as_success":
        finals = ["success" if s == "pending" else s for s in finals]
    if defect == "any_job_success":
        ok = any(s == "success" for s in finals)
    else:
        ok = all(s == "success" for s in finals)
    if not ok:
        return "fail"
    if policy == "review" and any(retried[t] for t in TESTS):
        return "hold"
    return "pass"


def simulate(scenario, policy, route, defect=None):
    defective, scripts = SCENARIOS[scenario]
    capacity = ROUTES[route] + (1 if defect == "pool_over" else 0)
    idempotent = policy in ("classified-idempotent", "review") and defect != "ignore_idempotency_key"
    attempts = {j: [] for j in ORDER}
    status = {j: "pending" for j in ORDER}
    retried = {j: False for j in ORDER}
    ready, running, trace, effects = ["build"], [], [], []
    verdict = gate_time = outcome = outcome_time = None
    now = 0
    guard = 0
    while True:
        guard += 1
        require(guard < 1000, f"did not terminate: {scenario} {policy} {route}")
        # completions, in DAG order
        for job in [j for j in ORDER if any(a["end"] == now and a["job"] == j for a in running)]:
            a = next(a for a in running if a["job"] == job and a["end"] == now)
            running.remove(a)
            n = len(attempts[job])
            out = (scripts.get(job) or ["success"])[min(n - 1, len(scripts.get(job) or ["success"]) - 1)]
            a["outcome"] = out
            if job == "publish" and out in ("success", "lost-ack"):
                if idempotent and effects:
                    a["effect"] = "found existing"
                else:
                    effects.append(dict(attempt=n, time=now))
                    a["effect"] = "written"
            trace.append(dict(time=now, event="end", job=job, attempt=n, outcome=out, effect=a.get("effect")))
            if out != "success" and n < BUDGET and retryable(policy, out, defect):
                retried[job] = True
                ready.append(job)
                trace.append(dict(time=now, event="retry", job=job, attempt=n + 1))
            else:
                status[job] = "success" if out == "success" else "failed"
                if job == "build":
                    if out == "success":
                        ready.extend(TESTS)
                    else:
                        for t in TESTS:
                            status[t] = "skipped"
                if job == "publish":
                    if out == "success":
                        outcome = "delivered"
                    else:
                        outcome = "unacknowledged-effect" if effects else "not-delivered"
                    outcome_time = now
        # gate
        gate_ready = all(status[t] != "pending" for t in TESTS)
        if defect == "unfinished_as_success":
            gate_ready = any(status[t] != "pending" for t in TESTS)
        if verdict is None and gate_ready:
            verdict, gate_time = aggregate(status, retried, policy, defect), now
            trace.append(dict(time=now, event="gate", verdict=verdict,
                              finals={t: status[t] for t in TESTS}))
            if verdict == "pass":
                ready.append("publish")
            else:
                status["publish"] = "skipped"
                outcome = "rejected" if verdict == "fail" else "held"
                outcome_time = now
        # starts
        while ready and len(running) < capacity:
            job = ready.pop(0)
            a = dict(job=job, start=now, end=now + DURATION[job])
            attempts[job].append(a)
            running.append(a)
            trace.append(dict(time=now, event="start", job=job, attempt=len(attempts[job]),
                              busy=len(running)))
        if not running:
            break
        now = min(a["end"] for a in running)
    return report(scenario, policy, route, defective, attempts, status, verdict, gate_time,
                  outcome, outcome_time, effects, trace)


def report(scenario, policy, route, defective, attempts, status, verdict, gate_time, outcome,
           outcome_time, effects, trace):
    occupancy = sum(a["end"] - a["start"] for j in ORDER for a in attempts[j])
    out = dict(
        scenario=scenario, policy=policy, route=route, defective=defective,
        outcome=outcome, verdict=verdict, makespan=outcome_time,
        attempts=sum(len(v) for v in attempts.values()), occupancy=occupancy,
        effects=len(effects), duplicate_effects=max(0, len(effects) - 1),
        false_success=outcome == "delivered" and defective,
        false_failure=outcome == "rejected" and not defective,
        final_status=status, trace=trace,
    )
    out["invariants"] = invariants(out, attempts, gate_time)
    return out


def invariants(out, attempts, gate_time):
    """Checked from the trace, independently of the scheduler's own bookkeeping."""
    problems = []
    capacity = ROUTES[out["route"]]
    for j in ORDER:
        if len(attempts[j]) > BUDGET:
            problems.append(f"{j} used {len(attempts[j])} attempts")
    spans = [(a["start"], a["end"]) for j in ORDER for a in attempts[j]]
    for t in sorted({s for s, _ in spans}):
        if sum(1 for s, e in spans if s <= t < e) > capacity:
            problems.append(f"pool over capacity at {t}")
    for a in attempts["publish"]:
        tests_done = [max(x["end"] for x in attempts[t]) for t in TESTS if attempts[t]]
        if len(tests_done) < len(TESTS) or a["start"] < max(tests_done):
            problems.append("publish started before every test finished")
        elif any(out["final_status"][t] != "success" for t in TESTS):
            problems.append("publish started without every test passing")
    if out["outcome"] not in ("delivered", "rejected", "held", "unacknowledged-effect", "not-delivered"):
        problems.append(f"no single outcome: {out['outcome']}")
    writes = sum(1 for e in out["trace"] if e.get("effect") == "written")
    if writes != out["effects"]:
        problems.append("effects do not match committed publish attempts")
    return problems


def run_roster():
    return [simulate(s, p, r) for s in SCENARIOS for p in POLICIES for r in ROUTES]


def summary(rows):
    by = {}
    for p in POLICIES:
        mine = [r for r in rows if r["policy"] == p and r["route"] == "parallel"]
        by[p] = dict(
            delivered_clean=sum(r["outcome"] == "delivered" and not r["defective"] for r in mine),
            false_success=sum(r["false_success"] for r in mine),
            false_failure=sum(r["false_failure"] for r in mine),
            held=sum(r["outcome"] == "held" for r in mine),
            duplicate_effects=sum(r["duplicate_effects"] for r in mine),
            unacknowledged=sum(r["outcome"] == "unacknowledged-effect" for r in mine),
            occupancy=sum(r["occupancy"] for r in mine),
        )
    return by


def main():
    rows = run_roster()
    violations = sum(len(r["invariants"]) for r in rows)
    print(json.dumps(dict(
        experiment="R08 pipeline retries, aggregation and duplicate effects (constructed virtual time)",
        budget=BUDGET, durations=DURATION, rows=rows, parallel_summary=summary(rows),
        invariant_violations=violations), indent=1, sort_keys=True))
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
