# Laboratory 4: Deployment containment and verified recovery

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

*Executable instructional fixture*

Read [Harbor Dispatch decision 7](../harbor-dispatch-case.md) and [Chapter 7](../../chapters/07-product-quality.md). This lab performs actual local SQLite writes and queries in a disposable database. Requests, faults, routing changes and observation completeness are controlled instructional inputs, not production traffic or measured deployment timing. It makes no network requests.

## Run offline

Python 3.10+ with its standard sqlite3 module. From this directory:

    python recovery_lab.py
    python -m py_compile recovery_lab.py

Compare semantic JSON against [the retained output](recovery_lab_expected.json):

    python -c "import json, subprocess, sys; a=json.loads(subprocess.check_output([sys.executable,'recovery_lab.py'])); b=json.load(open('recovery_lab_expected.json',encoding='utf-8')); sys.exit(0 if a==b else 1)"

The temporary database is removed automatically. Do not run this SQL against a real service. The repair resets one known fixture invariant; it is not a general backup or data restoration procedure.

## Predict before running

The fictional candidate receives 100 requests with four planted errors. Three or more errors triggers a stop request. Routing still points at the candidate until the stop takes effect. Another 50 requests reach the candidate with two errors. Each planted error corrupts a persisted setting. Switching the route to the prior version does not undo that mutation.

| Phase | Observations | Observed errors | Disposition |
|---|---:|---:|---|
| Canary | 100/100 | 4 | Stop requested |
| Before effective stop | 50/50 | 2 | Candidate still exposed |
| Prior route restored | 100/100 | 0 | Corrupt state; recovery not verified |
| Known invariant repaired | 100/100 | 0 | Bounded recovery verified |
| Incomplete telemetry | 99/100 | 0 | Recovery not verified |
| Unobserved phase | 0/100 | Unknown | No success evidence |

Six errors over 150 exposed operations are 4% in this constructed case, not a production risk estimate. The rollback-only phase passes an error-count oracle but fails the combined recovery oracle. After repair, the combined oracle checks expected count, zero errors, prior route identity and state invariant. This establishes only the specified fixture result. The candidate remains unverified.

In the missing-telemetry phase, 100 operations execute but one observation is deliberately omitted. The evaluator sees 99 observations, not the omitted outcome. Refusal follows the stipulated complete-sample contract, not a universal requirement to capture every event. An entirely unobserved phase has a null error count, not zero.

## Exercises

1. Change the number of operations after the stop request. Update the expected controls and distinguish request from effective containment.
2. Omit state repair and predict the recovery result. Explain why changing versions alone is insufficient after persistent side effects.
3. Restore the missing observation. Then propose a sampled rather than complete-census acceptance contract, with its assumptions and limits.
4. Specify the evidence required for actual service acceptance: artifact and route identity, persisted state and migrations, relevant workload and oracle, independent observations, legitimate authority and observation horizon.

Work in a disposable copy; retain output and change diff. These reader exercises are proposed, not author-executed successor tests. No actual deployment, real traffic, native qualification or production repair is established.

## Instructor notes

1. If 25 requests occur after the stop request with one stipulated fault, the candidate totals 125 exposures and five errors. The request timestamp alone does not mark effective stop. Reconcile the observed events with the actual route.
2. The prior route may report zero errors while the setting remains corrupt; combined recovery remains false without state repair.
3. Restoring the missing observation gives 100/100 under the original census rule. A sampled contract must specify selection, coverage, observation lag, risk threshold and uncertainty; it cannot silently turn an unknown observation into success.
4. Establish artifact and route identity, correct persistent state and migrations, representative workload, relevant oracle, complete-enough observations, authority, and an observation horizon. A fixture's repaired setting is not proof of production restoration.

A passing baseline replay is a determinism and expected-output check, not independent model validation. The notes explain predicted outcomes; learner modifications still need their own verification.

[Source](recovery_lab.py) · [Expected output](recovery_lab_expected.json) · [Lab 3](environment.md) · [Contents](../../README.md)

Next: [Laboratory 5 — Governance, revocation and duplicate effects](governance.md).
