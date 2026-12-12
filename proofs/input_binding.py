"""Controlled mutable-input experiment, not a production cache implementation."""
import hashlib
import json
import tempfile
from pathlib import Path

A, B = b'alpha', b'beta'
SCHEDULES = ('stable', 'before-read', 'aba', 'after-read', 'after-check')
POLICIES = ('pre-only', 'pre-post', 'snapshot')


def key(data):
    return hashlib.sha256(data).hexdigest()


def trial(path, schedule, policy):
    path.write_bytes(A)
    pinned = path.read_bytes()
    if schedule in ('before-read', 'aba'):
        path.write_bytes(B)
    consumed = pinned if policy == 'snapshot' else path.read_bytes()
    output = consumed.upper()
    if schedule == 'aba':
        path.write_bytes(A)
    if schedule == 'after-read':
        path.write_bytes(B)
    accepted = policy != 'pre-post' or path.read_bytes() == pinned
    if schedule == 'after-check':
        path.write_bytes(B)
    live = path.read_bytes()
    # Literal independent-of-transformation oracle for the two fixture inputs.
    expected = {A: b'ALPHA', B: b'BETA'}
    return dict(schedule=schedule, policy=policy, key=key(pinned),
                consumed_key=key(consumed), live_key=key(live),
                output=output.decode('ascii'), accepted=accepted,
                misbound=accepted and output != expected[pinned],
                stale_live=accepted and output != expected[live])


def experiment():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'input.txt'
        return [trial(path, schedule, policy) for schedule in SCHEDULES
                for policy in POLICIES]


def main():
    rows = experiment()
    summary = {p: {k: sum(r[k] for r in rows if r['policy'] == p)
                   for k in ('accepted', 'misbound', 'stale_live')}
               for p in POLICIES}
    expected = {'pre-only': {'accepted': 5, 'misbound': 2, 'stale_live': 3},
                'pre-post': {'accepted': 3, 'misbound': 1, 'stale_live': 2},
                'snapshot': {'accepted': 5, 'misbound': 0, 'stale_live': 3}}
    if summary != expected:
        raise AssertionError((summary, expected))
    print(json.dumps({'summary': summary, 'trials': rows}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
