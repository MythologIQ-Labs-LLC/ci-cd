# Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.
"""Offline SQLite rollout fixture; virtual exposure, not a production deployment."""
import json
from pathlib import Path
import sqlite3
import tempfile


def open_fixture(path):
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE routing (id INTEGER PRIMARY KEY CHECK(id=1),
          active TEXT NOT NULL, stop_requested INTEGER NOT NULL);
        INSERT INTO routing VALUES (1, 'candidate', 0);
        CREATE TABLE settings (id INTEGER PRIMARY KEY CHECK(id=1), value TEXT);
        INSERT INTO settings VALUES (1, 'valid');
        CREATE TABLE observations (phase TEXT, seq INTEGER, version TEXT,
          success INTEGER, PRIMARY KEY (phase, seq));
    """)
    return db


def requests(db, phase, count, faults=(), omit=()):
    """Real local writes; faults and arrival sequence are stipulated."""
    for seq in range(1, count + 1):
        with db:
            version = db.execute('SELECT active FROM routing').fetchone()[0]
            failed = version == 'candidate' and seq in faults
            if failed:
                db.execute("UPDATE settings SET value='corrupt' WHERE id=1")
            if seq not in omit:
                db.execute('INSERT INTO observations VALUES (?,?,?,?)',
                           (phase, seq, version, int(not failed)))
    return count


def summarize(db, phase, expected):
    count, errors = db.execute('SELECT COUNT(*), SUM(1-success) FROM observations '
                               'WHERE phase=?', (phase,)).fetchone()
    versions = [r[0] for r in db.execute('SELECT DISTINCT version FROM observations '
                                        'WHERE phase=? ORDER BY version', (phase,))]
    return dict(expected=expected, observed=count, errors=errors if count else None,
                versions=versions, complete=count == expected)


def recovery(db, phase):
    sample = summarize(db, phase, 100)
    state_ok = db.execute('SELECT value FROM settings').fetchone()[0] == 'valid'
    passed = (sample['complete'] and sample['errors'] == 0
              and sample['versions'] == ['prior'] and state_ok)
    return dict(sample=sample, state_ok=state_ok, verified=passed)


def run(path):
    db = open_fixture(path)
    try:
        requests(db, 'canary', 100, (1, 20, 40, 60))
        first = summarize(db, 'canary', 100)
        if first['complete'] and first['errors'] >= 3:
            with db:
                db.execute('UPDATE routing SET stop_requested=1 WHERE id=1')
        requested, active = db.execute('SELECT stop_requested, active FROM routing').fetchone()
        # Requesting a stop does not yet change the effective route.
        requests(db, 'stop_delay', 50, (5, 25))
        delay = summarize(db, 'stop_delay', 50)
        candidate_verified = (first['complete'] and delay['complete']
                              and first['errors'] + delay['errors'] == 0
                              and db.execute('SELECT value FROM settings').fetchone()[0] == 'valid')
        with db:
            db.execute("UPDATE routing SET active='prior' WHERE id=1")
        requests(db, 'rollback_only', 100)
        rollback = recovery(db, 'rollback_only')
        # Explicit repair of a known fixture invariant; do not restore real data this way.
        with db:
            db.execute("UPDATE settings SET value='valid' WHERE id=1")
        requests(db, 'recovered', 100)
        repaired = recovery(db, 'recovered')
        requests(db, 'missing_telemetry', 100, omit=(100,))
        missing = recovery(db, 'missing_telemetry')
        empty = summarize(db, 'unobserved', 100)
        return dict(first=first, stop_requested=bool(requested), route_at_request=active,
                    delay=delay, exposed_requests=first['observed'] + delay['observed'],
                    exposed_errors=first['errors'] + delay['errors'],
                    rollback_only=rollback, repaired=repaired, missing_telemetry=missing,
                    unobserved=empty, candidate_verified=candidate_verified)
    finally:
        db.close()


def main():
    with tempfile.TemporaryDirectory(prefix='harbor-recovery-') as tmp:
        row = run(Path(tmp) / 'fixture.db')
    controls = {
        'threshold_exceeded': row['first']['errors'] == 4 and row['stop_requested'],
        'request_not_effect': row['route_at_request'] == 'candidate',
        'delay_exposure': row['delay']['versions'] == ['candidate'] and row['delay']['errors'] == 2,
        'exposure_accounted': (row['exposed_requests'], row['exposed_errors']) == (150, 6),
        'route_restored': row['rollback_only']['sample']['versions'] == ['prior'],
        'green_not_recovery': row['rollback_only']['sample']['errors'] == 0 and not row['rollback_only']['verified'],
        'repair_verified': row['repaired']['verified'],
        'missing_not_pass': not row['missing_telemetry']['verified'],
        'empty_not_zero': row['unobserved']['errors'] is None and not row['unobserved']['complete'],
        'candidate_not_success': not row['candidate_verified'],
    }
    if not all(controls.values()):
        raise AssertionError(controls)
    print(json.dumps(dict(scope='constructed exposure; actual local SQLite state and writes',
                          result=row, controls=controls), indent=2))


if __name__ == '__main__':
    main()
