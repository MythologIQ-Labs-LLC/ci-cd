# Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.
"""Offline teaching fixture, not a production verifier or native Windows test."""
import hashlib
import hmac
import json

# Public fixture key: demonstrates integrity checking, not independent trust.
KEY = b'harbor-public-teaching-key'
BASE = dict(schema=1, docs=1, linux=1, windows=1, migration=1,
            target='windows-fixture', oracle=1, epoch=1)
DEPS = dict(docs=('schema', 'docs'), linux=('schema', 'linux'),
            windows=('schema', 'windows', 'target'),
            integration=('schema', 'migration'))


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()


def payload(name, state, deps):
    return dict(check=name, inputs={k: state[k] for k in deps[name]},
                oracle=state['oracle'], epoch=state['epoch'], result='PASS')


def sign(body):
    return hmac.new(KEY, canonical(body), hashlib.sha256).hexdigest()


def detector(name, state):
    # Synthetic predicates; target identity is checked separately by the receipt.
    return all(state[k] == 1 for k in DEPS[name] if k != 'target')


def issue_receipts():
    receipts = {}
    for name in DEPS:
        if detector(name, BASE):
            body = payload(name, BASE, DEPS)
            receipts[name] = dict(body=body, mac=sign(body))
    return receipts


def valid(receipt, expected):
    if not isinstance(receipt, dict) or set(receipt) != {'body', 'mac'}:
        return False
    body, mac = receipt['body'], receipt['mac']
    return (isinstance(mac, str) and len(mac) == 64
            and all(c in '0123456789abcdef' for c in mac) and body == expected
            and hmac.compare_digest(mac, sign(body)))


def decide(state, receipts, *, inventory_known=True, authority=True,
           deps=DEPS, force_full=False):
    executed, reused, failures = [], [], []
    for name in DEPS:
        if (not force_full and inventory_known
                and valid(receipts.get(name), payload(name, state, deps))):
            reused.append(name)
        else:
            executed.append(name)
            if not detector(name, state):
                failures.append(name)
    qualification = 'FAIL' if failures else 'PASS'
    return dict(qualification=qualification,
                admission='ADMIT' if not failures and authority else 'HOLD',
                executed=executed, reused=reused, failures=failures)


def run_cases():
    cases = [
        ('unchanged', {}, None, {}, 'ADMIT', 0, 'ADMIT'),
        ('linux_fault', {'linux': 0}, None, {}, 'HOLD', 1, 'HOLD'),
        ('shared_schema_fault', {'schema': 0}, None, {}, 'HOLD', 4, 'HOLD'),
        ('windows_fault', {'windows': 0}, None, {}, 'HOLD', 1, 'HOLD'),
        ('migration_fault', {'migration': 0}, None, {}, 'HOLD', 1, 'HOLD'),
        ('target_changed', {'target': 'other-fixture'}, None, {}, 'ADMIT', 1, 'ADMIT'),
        ('oracle_changed', {'oracle': 2}, None, {}, 'ADMIT', 4, 'ADMIT'),
        ('epoch_changed', {'epoch': 2}, None, {}, 'ADMIT', 4, 'ADMIT'),
        ('missing_receipt', {}, 'missing', {}, 'ADMIT', 1, 'ADMIT'),
        ('tampered_receipt', {}, 'tampered', {}, 'ADMIT', 1, 'ADMIT'),
        ('malformed_receipt', {}, 'malformed', {}, 'ADMIT', 1, 'ADMIT'),
        ('unknown_inventory', {}, None, {'inventory_known': False}, 'ADMIT', 4, 'ADMIT'),
        ('authority_missing', {}, None, {'authority': False}, 'HOLD', 0, 'HOLD'),
        ('unknown_inventory_fault', {'schema': 0}, None, {'inventory_known': False}, 'HOLD', 4, 'HOLD'),
        ('hidden_dependency', {'schema': 0}, 'incomplete', {}, 'ADMIT', 0, 'HOLD'),
    ]
    results = []
    for name, change, mutation, options, expected, executed, reference in cases:
        state, receipts = BASE | change, issue_receipts()
        if mutation == 'missing':
            del receipts['windows']
        elif mutation == 'tampered':
            receipts['windows']['mac'] = '0' * 64
        elif mutation == 'malformed':
            receipts['windows']['mac'] = 'é' * 64
        elif mutation == 'incomplete':
            # A consistently wrong projection can be signed and still be wrong.
            deps = {k: tuple(v for v in values if v != 'schema')
                    for k, values in DEPS.items()}
            receipts = {k: dict(body=payload(k, BASE, deps),
                                mac=sign(payload(k, BASE, deps))) for k in DEPS}
            options = options | {'deps': deps}
        actual = decide(state, receipts, **options)
        full = decide(state, receipts, force_full=True,
                      authority=options.get('authority', True))
        if (actual['admission'], len(actual['executed']), full['admission']) != (expected, executed, reference):
            raise AssertionError((name, actual, full))
        warnings = []
        if mutation in ('tampered', 'malformed'):
            warnings.append('RECEIPT_INTEGRITY_ANOMALY: investigate; fixture rerun does not resolve security incident')
        elif mutation == 'missing':
            warnings.append('RECEIPT_ABSENT: acquire applicable evidence')
        if 'target' in change or 'oracle' in change:
            warnings.append('RERUN_INSENSITIVE_TO_CHANGED_SEMANTICS: detector ignores changed target/oracle; no equivalence established')
        if mutation == 'incomplete':
            warnings.append('FALSE_ADMISSION_CONTROL: signed incomplete projection')
        results.append(dict(case=name, **actual, full_admission=full['admission'],
                            parity=actual['admission'] == full['admission'], warnings=warnings))
    return results


def cost(eligible, late=0):
    return eligible * 45 + (20 - eligible) * 100 + 500 + late * 25


def main():
    rows = run_cases()
    economics = dict(full=2000, favorable=cost(12), early_fallback=cost(7),
                     late_fallback=cost(7, 5), break_even=min(n for n in range(21) if cost(n) <= 2000))
    if list(economics.values()) != [2000, 1840, 2115, 2240, 10]:
        raise AssertionError(economics)
    if [r['case'] for r in rows if not r['parity']] != ['hidden_dependency']:
        raise AssertionError('expected one deliberately exposed false admission')
    integrity = {r['case'] for r in rows if any(w.startswith('RECEIPT_INTEGRITY_ANOMALY') for w in r['warnings'])}
    insensitive = {r['case'] for r in rows if any(w.startswith('RERUN_INSENSITIVE') for w in r['warnings'])}
    if integrity != {'tampered_receipt', 'malformed_receipt'} or insensitive != {'target_changed', 'oracle_changed'}:
        raise AssertionError('expected diagnostic warnings')
    print(json.dumps(dict(scope='synthetic teaching fixture', cases=rows,
                          economics=economics, controls=len(rows)), indent=2))


if __name__ == '__main__':
    main()
