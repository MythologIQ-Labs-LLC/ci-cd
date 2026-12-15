# Laboratory 5: Governance, revocation and duplicate effects

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

*Executable instructional fixture*

Read [Harbor Dispatch decisions 5 and 9](../harbor-dispatch-case.md) and [Chapter 9](../../chapters/09-procedural-efficacy.md). Use Python 3.10+ with sqlite3, standard library only. This program creates a fresh temporary SQLite database for each scenario. No real service, credentials, remote effect or actual authorization is involved.

## Execute
    python governance_lab.py
    python -m py_compile governance_lab.py

Compare the output semantically to [the retained JSON](governance_lab_expected.json):

    python -c "import json, subprocess, sys; a=json.loads(subprocess.check_output([sys.executable,'governance_lab.py'])); b=json.load(open('governance_lab_expected.json',encoding='utf-8')); sys.exit(0 if a==b else 1)"

## Predict before running

A decision binds a subject revision and an authority epoch. Another database connection may change either before an effect. The intentionally unsafe route trusts the old snapshot. The guarded route opens a write transaction, checks the effect key, checks current subject and authority for a new effect, and updates the local effect record and counter in the same transaction. Both connections operate on the same database. The interleavings are deterministic and sequentially orchestrated, not a stress test of concurrent threads.

| Case | Expected disposition | Final effects |
|---|---|---:|
| Valid decision | APPLIED | 1 |
| Stale subject, unsafe | APPLIED (incorrect) | 1 |
| Stale subject, guarded | HOLD | 0 |
| Revoked decision, unsafe | APPLIED (incorrect) | 1 |
| Revoked decision, guarded | HOLD | 0 |
| Epoch changed | HOLD | 0 |
| Authority unavailable | HOLD | 0 |
| Authority record absent | HOLD | 0 |
| Duplicate key, same decision | APPLIED, ALREADY_APPLIED | 1 |
| Duplicate after revocation | APPLIED, ALREADY_APPLIED, HOLD (new key) | 1 |
| Same key, different decision | APPLIED, CONFLICT | 1 |
| Injected failure then retry | ROLLED_BACK, APPLIED | 1 |
| Empty effect key | INVALID_KEY | 0 |

The duplicate response describes a historical effect; it is not a new permission to act. In a real system, permission to read historical outcomes is itself a separate obligation. The rollback control independently checks the other connection observes neither effect nor receipt before retry. The counter and receipt are in the same SQLite transaction. This cannot establish atomicity with a remote API, message broker, GitHub or deployment service.

## Exercises
1. Predict why adding a transaction to the unsafe route alone does not fix an already-stale decision. Move the current-subject check inside the transaction in a disposable copy.
2. Change the authority epoch without revocation; explain why a new decision is still needed under this fixture contract.
3. Compare replay of an identical effect key with a new key after revocation. Explain why historical acknowledgement is not a second effect.
4. Design a remote-effect experiment including response loss, retry, conflicting payload, reconciliation and authority changes. Identify the independent evidence needed at the actual effect boundary.

Retain the modified fixture, output and explanation. These reader exercises are proposed, not separately executed. The authority row is synthetic, not identity authentication; the effect key is scoped to one modeled operation; no cryptographic decision validation, concurrent stress, remote idempotency or production approval is established. Both adverse controls are retained intentionally.

## Instructor notes

1. A transaction around an unchecked stale decision does not establish current identity. Read and compare subject and authority inside the same effect transaction, and HOLD on mismatch. Remote effects require additional coordination.
2. Changing the authority epoch invalidates the previous decision under this contract even without an explicit revocation flag; a current decision is required.
3. The duplicate key returns a historical acknowledgement; the effect count remains one. A new key after revocation must HOLD. Authorization to read the old result is a separate obligation.
4. Inject response loss after a committed effect, retry with the same key and reconcile the remote effect and receipt; test a conflicting payload, an epoch change and a new key after revocation. Establish independent readback of effects, not just a successful client response.

A passing baseline replay is a determinism and expected-output check, not independent model validation. The notes explain predicted outcomes; learner modifications still need their own verification.

[Source](governance_lab.py) · [Expected output](governance_lab_expected.json) · [Lab 4](recovery.md) · [Contents](../../README.md)
