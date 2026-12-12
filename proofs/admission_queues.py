#!/usr/bin/env python3
"""R07: queue admission under accelerated arrival, and a small durable admission store.

Part 1 is a deterministic virtual-time queue simulation. Part 2 is a file-backed
admission journal whose restart and crash paths really execute (a subprocess
writes a partial record and exits abruptly). All workloads are constructed demo
data. Quantities are virtual minutes and requests, not measured runtime.
"""
import json
import os
import subprocess
import sys
import tempfile
import zlib

SERVICE = 10
DEADLINE = 30
POLICIES = ("unbounded", "unbounded-no-cancel", "bounded", "fair")
CAPACITIES = (1, 2)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


# ---------------------------------------------------------------- Part 1


def workload(name):
    """Return (requests as (id, tenant, arrival), withdrawals as (time, id))."""
    if name == "Q1-sparse":
        return [(f"r{i}", "A", 20 * i) for i in range(6)], []
    if name == "Q2-burst":
        return [(f"r{i}", "A", 0) for i in range(6)], []
    if name == "Q3-overload":
        return [(f"r{i}", "A", 5 * i) for i in range(12)], []
    if name == "Q4-withdrawn":
        return [(f"r{i}", "A", 0) for i in range(6)], [(15, "r1"), (15, "r3"), (15, "r4")]
    if name == "Q5-tenants":
        return [(f"A{i}", "A", 0) for i in range(6)] + [(f"B{i}", "B", 1) for i in range(2)], []
    if name.startswith("R-m"):
        m = int(name[3:])
        step = 20 // m
        return [(f"r{i}", "A", step * i) for i in range(120 // step)], []
    if name == "B-m2":
        return [(f"r{i}", "A", 40 * (i // 4)) for i in range(12)], []
    raise ValueError(name)


WORKLOADS = ("Q1-sparse", "Q2-burst", "Q3-overload", "Q4-withdrawn", "Q5-tenants", "R-m1", "R-m2", "R-m4", "B-m2")


class Request:
    def __init__(self, rid, tenant, arrival):
        self.id, self.tenant, self.arrival = rid, tenant, arrival
        self.state = "pending"
        self.withdrawn = False
        self.start = self.end = None
        self.starts = 0


def simulate(policy, workload_name, workers, defect=None):
    specs, withdrawals = workload(workload_name)
    reqs = [Request(*s) for s in specs]
    by_id = {r.id: r for r in reqs}
    honours = policy != "unbounded-no-cancel"
    limit = 2 * workers
    tenants = sorted({r.tenant for r in reqs})
    queue, slots, intervals = [], [None] * workers, []
    last_tenant = None
    busy = 0
    peak_backlog = 0
    peak_active = 0
    now = 0
    guard = 0

    def active():
        return len(queue) + sum(s is not None for s in slots)

    def free(slot, until):
        nonlocal busy
        r = slots[slot]
        busy += until - r.start
        intervals.append((slot, r.start, until, r.id))
        slots[slot] = None

    def pick():
        nonlocal last_tenant
        if policy == "fair":
            order = tenants
            if last_tenant in order:
                k = order.index(last_tenant) + 1
                order = order[k:] + order[:k]
            for t in order:
                for r in queue:
                    if r.tenant == t:
                        return r
        if defect == "fifo_skips_head" and len(queue) > 1:
            return queue[1]
        return queue[0]

    while True:
        guard += 1
        require(guard < 10000, f"simulation did not terminate: {policy} {workload_name} {workers}")
        # 1. completions
        for i, r in enumerate(slots):
            if r is not None and r.end == now:
                if r.withdrawn:
                    r.state = "wasted"
                elif now - r.arrival <= DEADLINE:
                    r.state = "useful"
                else:
                    r.state = "late"
                free(i, now)
        # cancelled-in-service whose worker the defect kept busy until the original end
        for i, r in enumerate(slots):
            if r is not None and r.state == "cancelled" and r.end == now:
                free(i, now)
        # 2. withdrawals
        for t, rid in withdrawals:
            if t != now:
                continue
            r = by_id[rid]
            require(r.state != "pending", f"withdrawal before arrival: {rid}")
            r.withdrawn = True
            if not honours:
                continue
            if r.state == "queued":
                queue.remove(r)
                r.state = "withdrawn"
            elif r.state == "in_service":
                r.state = "cancelled"
                if defect != "cancel_keeps_worker":
                    free(slots.index(r), now)
        # 3. arrivals
        for r in reqs:
            if r.arrival != now:
                continue
            r.active_at_arrival = active()
            at_limit = active() > limit if defect == "bound_at_k" else active() >= limit
            if policy == "bounded" and at_limit:
                r.state = "rejected"
            else:
                r.state = "queued"
                queue.append(r)
        # 4. starts
        for i in range(workers):
            if slots[i] is None and queue:
                r = pick()
                queue.remove(r)
                r.state, r.start, r.end = "in_service", now, now + SERVICE
                r.starts += 1
                slots[i] = r
                last_tenant = r.tenant
        peak_backlog = max(peak_backlog, len(queue))
        peak_active = max(peak_active, active())
        times = [r.arrival for r in reqs if r.arrival > now]
        times += [t for t, _ in withdrawals if t > now]
        times += [r.end for r in slots if r is not None]
        if not times:
            break
        now = min(times)
    return report(policy, workload_name, workers, reqs, busy, peak_backlog, peak_active, intervals, limit, defect)


def mean_latency(done):
    """Mean arrival-to-completion time, or None when nothing completed (not zero)."""
    return round(sum(r.end - r.arrival for r in done) / len(done), 3) if done else None


def report(policy, workload_name, workers, reqs, busy, peak_backlog, peak_active, intervals, limit, defect):
    count = lambda s: sum(r.state == s for r in reqs)
    delivered = [r for r in reqs if r.state in ("useful", "late", "wasted")]
    tenants = sorted({r.tenant for r in reqs})
    out = dict(
        policy=policy, workload=workload_name, workers=workers,
        offered=len(reqs), rejected=count("rejected"), withdrawn=count("withdrawn"),
        cancelled=count("cancelled"), useful=count("useful"), late=count("late"), wasted=count("wasted"),
        admitted=len(reqs) - count("rejected"),
        busy=busy, peak_backlog=peak_backlog, peak_active=peak_active,
        last_completion=max((r.end for r in delivered), default=0),
        mean_wait=round(sum(r.start - r.arrival for r in delivered) / len(delivered), 3) if delivered else None,
        tenant_mean_latency={t: mean_latency([r for r in delivered if r.tenant == t]) for t in tenants},
        completions={r.id: r.end for r in delivered},
        rejected_ids=[r.id for r in reqs if r.state == "rejected"],
    )
    if defect == "drop_withdrawn_accounting":
        out["withdrawn"] = 0
    out["obligations"] = obligations(out, reqs, intervals, limit)
    return out


def obligations(out, reqs, intervals, limit):
    problems = []
    terminal = ("rejected", "withdrawn", "cancelled", "useful", "late", "wasted")
    for r in reqs:
        if r.state not in terminal:
            problems.append(f"{r.id} ended in non-terminal state {r.state}")
        if r.starts > 1:
            problems.append(f"{r.id} served {r.starts} times")
    total = sum(out[k] for k in terminal)
    if total != out["offered"]:
        problems.append(f"accounting: {total} terminal outcomes for {out['offered']} offered")
    for slot in {s for s, *_ in intervals}:
        spans = sorted((a, b) for s, a, b, _ in intervals if s == slot)
        for (a1, b1), (a2, b2) in zip(spans, spans[1:]):
            if a2 < b1:
                problems.append(f"worker {slot} overlapped at {a2}")
    if out["policy"] == "bounded" and out["peak_active"] > limit:
        problems.append(f"bound exceeded: {out['peak_active']} active with limit {limit}")
    if out["policy"] != "bounded" and out["rejected"]:
        problems.append("request rejected without a bound")
    for r in reqs:
        if r.state == "rejected" and r.active_at_arrival != limit:
            problems.append(f"{r.id} rejected with {r.active_at_arrival} active, limit {limit}")
    return problems


def run_roster():
    rows = []
    for w in WORKLOADS:
        for c in CAPACITIES:
            for p in POLICIES:
                rows.append(simulate(p, w, c))
    return rows


# ---------------------------------------------------------------- Part 2


class CorruptJournal(Exception):
    pass


def _encode(record):
    body = json.dumps(record, sort_keys=True, separators=(",", ":"))
    return json.dumps(dict(record, crc=zlib.crc32(body.encode())), sort_keys=True, separators=(",", ":")) + "\n"


def _decode(line):
    try:
        record = json.loads(line)
        crc = record.pop("crc")
    except (ValueError, KeyError, AttributeError, TypeError):
        return None
    body = json.dumps(record, sort_keys=True, separators=(",", ":"))
    return record if zlib.crc32(body.encode()) == crc else None


class AdmissionStore:
    """Append-only admission journal. One admission per idempotency key, ever."""

    def __init__(self, path, capacity, defect=None):
        self.path, self.capacity, self.defect = path, capacity, defect
        self.keys = {}   # key -> dict(seq, state)
        self.seq = 0
        self.recovered = None
        self._open()

    def _open(self):
        data = open(self.path, "rb").read() if os.path.exists(self.path) else b""
        lines = data.split(b"\n")
        tail = lines.pop()  # bytes after the last newline: empty, or a torn write
        good = 0
        records = []
        for i, raw in enumerate(lines):
            record = _decode(raw.decode("utf-8", "replace"))
            if record is None or record.get("seq") != len(records) + 1:
                last = i == len(lines) - 1 and not tail
                if last or self.defect == "skip_corrupt":
                    if last:
                        self.recovered = "failed final record discarded"
                    continue
                raise CorruptJournal(f"record {i + 1} is corrupt and is not the final record")
            records.append(record)
            good += len(raw) + 1
        if tail:
            self.recovered = "torn final record discarded"
        if self.recovered and self.defect != "keep_torn_tail":
            with open(self.path, "r+b") as f:
                f.truncate(good)
                f.flush()
                os.fsync(f.fileno())
        for record in records:
            self._apply(record)

    def _apply(self, record):
        self.seq = record["seq"]
        key, op = record["key"], record["op"]
        if op == "admit":
            self.keys[key] = dict(seq=record["seq"], state="active")
        else:
            self.keys[key]["state"] = "cancelled" if op == "cancel" else "completed"

    def _append(self, op, key, partial=False):
        record = dict(seq=self.seq + 1, op=op, key=key)
        line = _encode(record).encode()
        with open(self.path, "ab") as f:
            if partial:
                f.write(line[: len(line) // 2])
                f.flush()
                os.fsync(f.fileno())
                os._exit(137)
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
        self._apply(record)
        return record["seq"]

    def active(self):
        return sorted(k for k, v in self.keys.items() if v["state"] == "active")

    def admit(self, key, crash=False):
        if key in self.keys and self.defect != "ignore_idempotency":
            return "duplicate", self.keys[key]["seq"]
        if len(self.active()) >= self.capacity:
            return "rejected", None
        return "admitted", self._append("admit", key, partial=crash)

    def cancel(self, key):
        if key not in self.keys:
            return "unknown"
        state = self.keys[key]["state"]
        if state != "active":
            return f"already-{state}"
        self._append("cancel", key)
        return "cancelled"

    def complete(self, key):
        if key not in self.keys or self.keys[key]["state"] != "active":
            return "not-active"
        self._append("complete", key)
        return "completed"

    def journal(self):
        return [r for r in (_decode(l) for l in open(self.path).read().splitlines()) if r]


def one_admission_per_key(journal):
    admits = [key for _, op, key in journal if op == "admit"]
    return len(admits) == len(set(admits))


def durable_roster(workdir, defect=None):
    """Run the registered event roster. Returns observed outcomes, step by step."""
    path = os.path.join(workdir, "admissions.jsonl")
    if os.path.exists(path):
        os.remove(path)
    seen = []

    def store():
        return AdmissionStore(path, 2, defect)

    s = store()
    seen.append(["admit a", list(s.admit("a"))])
    seen.append(["admit a", list(s.admit("a"))])
    seen.append(["admit b", list(s.admit("b"))])
    seen.append(["admit c", list(s.admit("c"))])
    s = store()
    seen.append(["restart, admit c", list(s.admit("c"))])
    seen.append(["cancel a", s.cancel("a")])
    seen.append(["admit c", list(s.admit("c"))])
    seen.append(["complete b", s.complete("b")])
    seen.append(["admit b", list(s.admit("b"))])
    # Never spawn from inside a crash child: a broken dispatch must not recurse.
    require("ADMISSION_QUEUES_CRASH_CHILD" not in os.environ, "crash child tried to spawn another")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", ADMISSION_QUEUES_CRASH_CHILD="1")
    crash = subprocess.run([sys.executable, os.path.abspath(__file__), "--crash-admit", path, "d"],
                           env=env, capture_output=True, text=True)
    s = store()
    seen.append(["crash mid-admit d, restart", dict(child_exit=crash.returncode, recovered=s.recovered,
                                                    active=s.active())])
    seen.append(["admit d", list(s.admit("d"))])
    seen.append(["cancel b", s.cancel("b")])
    seen.append(["cancel z", s.cancel("z")])
    try:
        s = store()
        journal = [[r["seq"], r["op"], r["key"]] for r in s.journal()]
        final = dict(reopened=True, journal=journal, active=s.active(),
                     one_admission_per_key=one_admission_per_key(journal))
    except CorruptJournal as e:
        final = dict(reopened=False, error=str(e))
    seen.append(["reopen and read journal", final])
    lines = open(path, "rb").read().split(b"\n")
    lines[1] = lines[1].replace(b'"op":', b'"oq":')  # damage the second record, keep the rest
    open(path, "wb").write(b"\n".join(lines))
    try:
        store()
        seen.append(["corrupt middle record, reopen", "opened"])
    except CorruptJournal:
        seen.append(["corrupt middle record, reopen", "refused"])
    return seen


def main(argv):
    if os.environ.get("ADMISSION_QUEUES_CRASH_CHILD") and argv[:1] != ["--crash-admit"]:
        return 3  # a crash child must never run the roster again: no recursive spawning
    if argv[:1] == ["--crash-admit"]:
        AdmissionStore(argv[1], 2).admit(argv[2], crash=True)
        return 2  # not reached: the partial write exits with 137
    rows = run_roster()
    with tempfile.TemporaryDirectory() as d:
        durable = durable_roster(d)
    violations = sum(len(r["obligations"]) for r in rows)
    print(json.dumps(dict(
        experiment="R07 queue admission and durable admission (constructed virtual time and demo data)",
        service=SERVICE, deadline=DEADLINE, queue_rows=rows, durable_roster=durable,
        obligation_violations=violations), indent=1, sort_keys=True))
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
