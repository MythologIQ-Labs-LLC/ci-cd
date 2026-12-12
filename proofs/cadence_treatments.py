"""Constructed qualification-cadence simulator for Chapter 2 (R05, issue #10).

Deterministic virtual time; quantities are execution units and virtual minutes,
not runner-minutes, bills or measured queue behaviour. Faulty changes are
ejected (no repair or retry). Interaction faults, flaky failures and detector
misses are not modelled. Predictions and hand-derived oracle cells were
pre-registered on issue #10 and are compared by test_cadence_treatments.py.
"""
import json
import sys

UNIT = 2
SETUPS = (0, 10, 60)
CAPACITIES = (1, 3)
TREATMENTS = ("serial", "batch2", "batch4", "batch8", "speculative")


def workload(name):
    """Arrivals as (change, time, faulty); revisions as (change, time, faulty)."""
    if name == "W1-sparse-clean":
        return [(i, 30 * (i - 1), False) for i in range(1, 9)], []
    if name == "W2-bursty-clean":
        return [(i, 0, False) for i in range(1, 9)], []
    if name == "W3-bursty-one-fault":
        return [(i, 0, i == 2) for i in range(1, 9)], []
    if name == "W4-bursty-dispersed":
        return [(i, 0, i % 2 == 0) for i in range(1, 9)], []
    if name == "W5-supersession":
        return [(i, 10 * (i - 1), False) for i in range(1, 9)], [(2, 15, False)]
    raise ValueError(name)


WORKLOADS = ("W1-sparse-clean", "W2-bursty-clean", "W3-bursty-one-fault", "W4-bursty-dispersed", "W5-supersession")


class Revision:
    def __init__(self, change, rev, enqueued, faulty):
        self.change, self.rev, self.enqueued, self.faulty = change, rev, enqueued, faulty
        self.superseded = False   # true state of the world
        self.known_stale = False  # what the scheduler has noticed
        self.decision = None

    @property
    def label(self):
        return f"{self.change}" + "'" * self.rev


class Run:
    def __init__(self, start, prefix, tested, setup):
        self.start, self.prefix, self.tested = start, tuple(prefix), tuple(tested)
        self.end = start + setup + UNIT * len(tested)
        self.status = "running"  # running, completed, cancelled, used, discarded

    def fails(self):
        return any(r.faulty for r in self.prefix + self.tested)


def simulate(treatment, setup, capacity, workload_name, supersession="cancel", defect=None):
    arrivals, revisions = workload(workload_name)
    pending = sorted([(t, 0, Revision(c, 0, t, f)) for c, t, f in arrivals], key=lambda x: (x[0], x[2].change))
    events = sorted([(t, c, f) for c, t, f in revisions])
    queue, base, runs, isolate, offered, log = [], [], [], [], [], []
    slots = capacity if treatment == "speculative" else 1
    batch = int(treatment[5:]) if treatment.startswith("batch") else 1
    now = 0
    steps = 0

    def decide(rev, what, run):
        rev.decision = dict(kind=what, time=now, start=run.start if run else None)
        if rev in queue:
            queue.remove(rev)
        if rev in isolate:
            isolate.remove(rev)
        log.append((now, rev.label, what))

    def cancel(run):
        run.status = "cancelled"
        run.end_charged = now

    def in_flight(rev):
        return any(rev in r.tested for r in runs if r.status in ("running", "completed"))

    def invalidate(predicate):
        for r in runs:
            if r.status in ("running", "completed") and predicate(r):
                if r.status == "running":
                    cancel(r)
                else:
                    r.status = "discarded"

    def future_work():
        return any(t > now for t, _, _ in pending) or any(t > now for t, _, _ in events)

    while True:
        steps += 1
        if steps > 10000:
            raise RuntimeError(f"simulation did not terminate: {treatment} {setup} {capacity} {workload_name}")
        for t, _, rev in pending:
            if t == now:
                queue.append(rev)
                offered.append(rev)
        for t, change, faulty in events:
            if t != now:
                continue
            old = next(r for r in offered if r.change == change and not r.superseded)
            new = Revision(change, old.rev + 1, now, faulty)
            if old.decision is not None:
                # Already decided before the revision arrived: the revision is an
                # ordinary follow-up change, not a supersession.
                queue.append(new)
                offered.append(new)
                continue
            old.superseded = True
            if supersession == "cancel":
                old.known_stale = True
                invalidate(lambda r: old in r.prefix or old in r.tested)
                decide(old, "superseded", None)
            queue.append(new)
            offered.append(new)
        # Completions, processed in queue order.
        for r in runs:
            if r.status == "running" and r.end == now:
                r.status = "completed"
        progress = True
        while progress and queue:
            steps += 1
            if steps > 10000:
                raise RuntimeError(f"decision loop did not terminate: {treatment} {setup} {capacity} {workload_name}")
            progress = False
            head = queue[0]
            done = [r for r in runs if r.status == "completed" and r.tested[0] is head]
            if not done:
                break
            run = done[0]
            stale = [x for x in run.prefix + run.tested if x.superseded]
            if stale and defect != "admit_stale":
                run.status = "discarded"
                for x in stale:
                    x.known_stale = True
                    if x.decision is None:
                        decide(x, "superseded", None)
                invalidate(lambda r: any(x in r.prefix or x in r.tested for x in stale))
                progress = True
                continue
            if list(run.prefix) != base and defect != "keep_stale_prefix":
                run.status = "discarded"
                progress = True
                continue
            run.status = "used"
            if run.fails() and not (defect == "admit_failed_batch" and len(run.tested) > 1):
                if len(run.tested) == 1 and defect == "drop_held":
                    queue.remove(head)
                elif len(run.tested) == 1:
                    decide(head, "held", run)
                    if defect not in ("keep_stale_prefix", "no_hold_invalidation"):
                        invalidate(lambda r: head in r.prefix)
                else:
                    isolate.extend(x for x in run.tested if x not in isolate)
            else:
                for x in run.tested:
                    base.append(x)
                    decide(x, "delivered", run)
            progress = True
        # Start runs.
        running = [r for r in runs if r.status == "running"]
        awaiting = [r for r in runs if r.status == "completed"]
        if treatment == "speculative":
            while len([r for r in runs if r.status == "running"]) < slots:
                ahead = [x for x in queue if in_flight(x)]
                nxt = next((x for x in queue if not in_flight(x)), None)
                if nxt is None or queue.index(nxt) != len(ahead):
                    break
                runs.append(Run(now, base + ahead, (nxt,), setup))
        elif not running and not awaiting and queue:
            if isolate:
                runs.append(Run(now, base, (isolate[0],), setup))
            elif treatment == "serial":
                runs.append(Run(now, base, (queue[0],), setup))
            elif len(queue) >= batch or not future_work():
                runs.append(Run(now, base, tuple(queue[:batch]), setup))
        times = [t for t, _, _ in pending if t > now] + [t for t, _, _ in events if t > now]
        times += [r.end for r in runs if r.status == "running"]
        if not times:
            break
        now = min(times)

    return report(treatment, setup, capacity, workload_name, supersession, offered, runs, base, queue)


def report(treatment, setup, capacity, workload_name, supersession, offered, runs, base, queue):
    def charged(r):
        return (r.end_charged if r.status == "cancelled" else r.end) - r.start

    decided = [r for r in offered if r.decision and r.decision["kind"] in ("delivered", "held")]
    first = min(r.enqueued for r in offered)
    last = max(r.decision["time"] for r in offered if r.decision)
    out = dict(
        treatment=treatment, setup=setup, capacity=capacity, workload=workload_name, supersession=supersession,
        offered=len(offered),
        delivered=sum(r.decision["kind"] == "delivered" for r in offered if r.decision),
        held=sum(r.decision["kind"] == "held" for r in offered if r.decision),
        superseded=sum(r.decision["kind"] == "superseded" for r in offered if r.decision),
        undecided=len([r for r in offered if not r.decision]),
        work=sum(charged(r) for r in runs),
        discarded_work=sum(charged(r) for r in runs if r.status in ("cancelled", "discarded")),
        runs=len(runs),
        discarded_runs=sum(r.status in ("cancelled", "discarded") for r in runs),
        makespan=last - first,
        mean_latency=sum(r.decision["time"] - r.enqueued for r in decided) / len(decided),
        mean_wait=sum(r.decision["start"] - r.enqueued for r in decided) / len(decided),
        admitted=[r.label for r in base],
        obligations=obligations(offered, base, runs),
    )
    return out


def obligations(offered, base, runs):
    """Independent of the scheduler's bookkeeping: recompute from final state."""
    problems = []
    for r in offered:
        if r.faulty and r in base:
            problems.append(f"faulty {r.label} admitted")
        if r.superseded and r in base:
            problems.append(f"superseded {r.label} admitted")
        if not r.faulty and not r.superseded and r not in base:
            problems.append(f"clean current {r.label} not admitted")
        if r.decision is None:
            problems.append(f"{r.label} silently dropped")
    for i, r in enumerate(base):
        support = [x for x in runs if x.status == "used" and r in x.tested]
        if not support or list(support[-1].prefix) + list(support[-1].tested[:support[-1].tested.index(r)]) != base[:i]:
            problems.append(f"{r.label} admitted without a run on its exact prefix")
    return problems


def compare(rows):
    eligible = [r for r in rows if not r["obligations"]]
    vec = {id(r): (r["work"], r["makespan"], r["mean_latency"]) for r in eligible}
    result = {}
    for r in eligible:
        name = r["treatment"] + ("" if r["workload"] != "W5-supersession" else f"/{r['supersession']}")
        v = vec[id(r)]
        dominated = any(all(a <= b for a, b in zip(vec[id(o)], v)) and vec[id(o)] != v for o in eligible)
        ties = sorted(o["treatment"] + ("" if o["workload"] != "W5-supersession" else f"/{o['supersession']}")
                      for o in eligible if o is not r and vec[id(o)] == v)
        result[name] = dict(status="disfavored" if dominated else "favored", tied_with=ties)
    return result


def run_roster():
    cells = []
    for w in WORKLOADS:
        policies = ("keep", "cancel") if w == "W5-supersession" else ("cancel",)
        for s in SETUPS:
            for c in CAPACITIES:
                rows = [simulate(t, s, c, w, p) for t in TREATMENTS for p in policies]
                cells.append(dict(workload=w, setup=s, capacity=c, rows=rows, comparison=compare(rows)))
    return cells


def main():
    cells = run_roster()
    violations = sum(len(r["obligations"]) for c in cells for r in c["rows"])
    print(json.dumps(dict(
        experiment="R05 qualification cadence treatments (constructed virtual time; execution units, not billing)",
        cells=cells, obligation_violations=violations), indent=1, sort_keys=True))
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
