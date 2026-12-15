# Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.
"""Deterministic virtual-time teaching model; no real CI or timing benchmark."""
import heapq
import itertools
import json


def schedule(batch, slots):
    """Eight arrivals, five minutes apart; FIFO complete batches, no faults."""
    if batch not in (1, 2, 4, 8) or slots < 1:
        raise ValueError('unsupported batch or slot count')
    workers = [(0, i) for i in range(slots)]
    heapq.heapify(workers)
    jobs, delays = [], []
    for first in range(0, 8, batch):
        arrivals = [5 * i for i in range(first, first + batch)]
        ready = arrivals[-1]
        free, worker = heapq.heappop(workers)
        start = max(ready, free)
        end = start + 20 + 2 * batch
        heapq.heappush(workers, (end, worker))
        jobs.append((start, end, worker))
        delays.extend(end - a for a in arrivals)
    edges = sorted({t for a, b, _ in jobs for t in (a, b)})
    union = sum(b - a for a, b in zip(edges, edges[1:])
                if any(s <= a and b <= e for s, e, _ in jobs))
    work = sum(e - s for s, e, _ in jobs)
    envelope = max(e for _, e, _ in jobs) - min(s for s, _, _ in jobs)
    return dict(batch=batch, slots=slots, work=work, union=union,
                envelope=envelope, overlap=work-union, gap=envelope-union,
                makespan=max(e for _, e, _ in jobs),
                mean_lead=sum(delays)/8, formation=(batch-1)*5/2,
                admitted=8)


def diagnosis():
    """Four planted faults among eight; two fixed groups; no scheduling claim."""
    counts = {-60: 0, -18: 0, 24: 0}
    for faults in itertools.combinations(range(8), 4):
        faults = set(faults)
        for mask in range(16):
            found = {f for i, f in enumerate(sorted(faults)) if mask & (1 << i)}
            groups = [set(range(4)), set(range(4, 8))]
            bad = sum(bool(faults & g) for g in groups)
            remaining = sum(bool((faults-found) & g) for g in groups)
            baseline = 56 + 42 * bad
            early = 56 + 24 + 42 * remaining
            delta = early - baseline
            if delta != 24 - 42 * (bad - remaining):
                raise AssertionError('diagnosis identity')
            counts[delta] += 1
    return dict(comparisons=sum(counts.values()),
                delta_counts={str(k): v for k, v in counts.items()})


def queue(arrivals, capacity, days=5):
    """Unique accepted scope, same-day service, no abandonment or faults."""
    inventory, admitted, history = 0, 0, []
    for day in range(1, days+1):
        inventory += arrivals
        served = min(inventory, capacity)
        inventory -= served
        admitted += served
        if inventory != day * arrivals - admitted:
            raise AssertionError('scope conservation')
        history.append(inventory)
    return dict(arrivals=arrivals*days, admitted=admitted, unfinished=inventory,
                daily_unfinished=history)


def main():
    rows = [schedule(b, s) for s in (1, 3) for b in (1, 2, 4, 8)]
    diag = diagnosis()
    queues = [queue(a, c) for a, c in ((4, 4), (8, 4), (8, 6), (8, 8))]
    expected = [(176, 176, 81.5), (96, 101, 47.5), (56, 71, 39.5), (36, 71, 53.5),
                (176, 71, 28.125), (96, 59, 26.5), (56, 63, 35.5), (36, 71, 53.5)]
    # Fixed expected controls are verified independently of the report format.
    for row, target in zip(rows, expected):
        if (row['work'], row['makespan'], row['mean_lead']) != target:
            raise AssertionError((row, target))
    if diag != {'comparisons': 1120, 'delta_counts': {'-60': 68, '-18': 474, '24': 578}}:
        raise AssertionError(diag)
    if [q['unfinished'] for q in queues] != [0, 20, 10, 0]:
        raise AssertionError(queues)
    print(json.dumps(dict(scope='constructed virtual-time teaching model', schedules=rows,
                          diagnosis=diag, queues=queues), indent=2))


if __name__ == '__main__':
    main()
