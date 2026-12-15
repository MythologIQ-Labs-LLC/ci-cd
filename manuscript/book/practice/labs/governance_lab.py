# Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.
"""Local SQLite teaching fixture: no actual authorization or remote effects."""
import json
from pathlib import Path
import sqlite3
import tempfile


def initialize(path):
    db = sqlite3.connect(path, isolation_level=None)
    db.executescript('''
        CREATE TABLE authority (id INTEGER PRIMARY KEY, epoch INTEGER, allowed INTEGER);
        INSERT INTO authority VALUES (1, 1, 1);
        CREATE TABLE subject (id INTEGER PRIMARY KEY, revision TEXT);
        INSERT INTO subject VALUES (1, 'r1');
        CREATE TABLE effects (id TEXT PRIMARY KEY, revision TEXT, epoch INTEGER);
        CREATE TABLE state (id INTEGER PRIMARY KEY, count INTEGER);
        INSERT INTO state VALUES (1, 0);
    ''')
    return db


def snapshot(db):
    row = db.execute('SELECT epoch, allowed FROM authority WHERE id=1').fetchone()
    revision = db.execute('SELECT revision FROM subject WHERE id=1').fetchone()[0]
    return (revision, row[0]) if row and row[1] == 1 else None


def effect(db, key, decision):
    db.execute('INSERT INTO effects VALUES (?,?,?)', (key, *decision))
    db.execute('UPDATE state SET count=count+1 WHERE id=1')


def unsafe(db, key, decision):
    # Deliberate anti-pattern: trust a previously read decision at the effect boundary.
    with_transaction = decision is not None
    if not with_transaction:
        return 'HOLD'
    db.execute('BEGIN IMMEDIATE')
    try:
        effect(db, key, decision)
        db.commit()
        return 'APPLIED'
    except BaseException:
        db.rollback()
        raise


def guarded(db, key, decision, *, inject_failure=False):
    if not isinstance(key, str) or not key:
        return 'INVALID_KEY'
    if decision is None:
        return 'HOLD'
    db.execute('BEGIN IMMEDIATE')
    try:
        prior = db.execute('SELECT revision, epoch FROM effects WHERE id=?', (key,)).fetchone()
        if prior is not None:
            # Historical acknowledgement, not new authorization or a second effect.
            result = 'ALREADY_APPLIED' if prior == decision else 'CONFLICT'
        elif snapshot(db) != decision:
            result = 'HOLD'
        else:
            effect(db, key, decision)
            if inject_failure:
                raise RuntimeError('injected failure before commit')
            result = 'APPLIED'
        db.commit()
        return result
    except BaseException:
        db.rollback()
        raise


def inspect(db):
    count = db.execute('SELECT count FROM state').fetchone()[0]
    entries = db.execute('SELECT COUNT(*) FROM effects').fetchone()[0]
    return count, entries


def scenario(path, name):
    db = initialize(path)
    other = sqlite3.connect(path, isolation_level=None)
    try:
        decision = snapshot(db)
        results = []
        if name in ('stale_unsafe', 'stale_guarded'):
            other.execute("UPDATE subject SET revision='r2'")
        if name in ('revoked_unsafe', 'revoked_guarded', 'missing_authority'):
            other.execute('UPDATE authority SET epoch=2, allowed=0')
        if name == 'missing_authority':
            decision = snapshot(db)
        if name == 'missing_authority_row':
            other.execute('DELETE FROM authority')
        if name == 'epoch_changed':
            other.execute('UPDATE authority SET epoch=2')
        if name.endswith('_unsafe'):
            results.append(unsafe(db, 'e1', decision))
        elif name == 'rollback_retry':
            try:
                guarded(db, 'e1', decision, inject_failure=True)
            except RuntimeError as error:
                if str(error) != 'injected failure before commit':
                    raise
                results.append('ROLLED_BACK')
            if inspect(other) != (0, 0):
                raise AssertionError('partial transaction survived')
            results.append(guarded(db, 'e1', decision))
        elif name == 'invalid_key':
            results.append(guarded(db, '', decision))
        else:
            results.append(guarded(db, 'e1', decision))
            if name == 'duplicate':
                results.append(guarded(other, 'e1', decision))
            elif name == 'duplicate_after_revocation':
                other.execute('UPDATE authority SET epoch=2, allowed=0')
                results.append(guarded(other, 'e1', decision))
                results.append(guarded(other, 'e2', decision))
            elif name == 'conflicting_key':
                other.execute("UPDATE subject SET revision='r2'")
                results.append(guarded(other, 'e1', snapshot(other)))
        count, entries = inspect(other)
        return dict(case=name, dispositions=results, effects=count, receipts=entries)
    finally:
        other.close()
        db.close()


EXPECTED = {
    'valid': (['APPLIED'], 1),
    'stale_unsafe': (['APPLIED'], 1),
    'stale_guarded': (['HOLD'], 0),
    'revoked_unsafe': (['APPLIED'], 1),
    'revoked_guarded': (['HOLD'], 0),
    'epoch_changed': (['HOLD'], 0),
    'missing_authority': (['HOLD'], 0),
    'missing_authority_row': (['HOLD'], 0),
    'duplicate': (['APPLIED', 'ALREADY_APPLIED'], 1),
    'duplicate_after_revocation': (['APPLIED', 'ALREADY_APPLIED', 'HOLD'], 1),
    'conflicting_key': (['APPLIED', 'CONFLICT'], 1),
    'rollback_retry': (['ROLLED_BACK', 'APPLIED'], 1),
    'invalid_key': (['INVALID_KEY'], 0),
}


def main():
    with tempfile.TemporaryDirectory(prefix='harbor-authority-') as tmp:
        rows = [scenario(Path(tmp) / (name + '.db'), name) for name in EXPECTED]
    for row in rows:
        dispositions, count = EXPECTED[row['case']]
        if (row['dispositions'], row['effects'], row['receipts']) != (dispositions, count, count):
            raise AssertionError(row)
    print(json.dumps(dict(scope='constructed decisions; actual local SQLite transactions',
                          controls=len(rows), cases=rows), indent=2))


if __name__ == '__main__':
    main()
