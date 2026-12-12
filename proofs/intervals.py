"""Constructed interval accounting; not provider billing or critical-path inference."""
import json


def account(intervals):
    """Count nonempty integer half-open intervals; refuse incomplete/invalid data."""
    if not intervals:
        raise ValueError("empty roster is not a verified zero-work outcome")
    events = {}
    total = 0
    for start, end in intervals:
        if type(start) is not int or type(end) is not int or end <= start:
            raise ValueError("invalid interval")
        total += end - start
        events[start] = events.get(start, 0) + 1
        events[end] = events.get(end, 0) - 1
    active = union = peak = 0
    previous = min(events)
    for timestamp, delta in sorted(events.items()):
        if active > 0:
            union += timestamp - previous
        active += delta
        peak = max(peak, active)
        previous = timestamp
    envelope = max(events) - min(events)
    return {"aggregate": total, "union": union, "envelope": envelope,
            "overlap_excess": total - union, "uncovered": envelope - union,
            "peak": peak}


def main():
    # Stipulated intervals in arbitrary time units, not historical observations.
    result = account([(0, 5), (2, 6), (8, 10)])
    expected = {"aggregate": 11, "union": 8, "envelope": 10,
                "overlap_excess": 3, "uncovered": 2, "peak": 2}
    if result != expected:
        raise AssertionError((result, expected))
    for invalid in ([], [(5, 2)], [(0, 0)], [(0, None)]):
        try:
            account(invalid)
        except ValueError:
            continue
        raise AssertionError("invalid roster accepted")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
