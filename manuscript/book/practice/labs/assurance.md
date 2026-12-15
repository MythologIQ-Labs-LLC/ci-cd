# Laboratory 1: When can a verification receipt be reused?

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

*Executable instructional fixture*

This lab follows [Harbor Dispatch decisions 1–3, 5, 6, 8 and 9](../harbor-dispatch-case.md). It exercises real Python predicates, canonical JSON, HMAC calculation, comparison, route selection and economic arithmetic over synthetic inputs. It is not a production security boundary, an actual Windows installation or an experiment measuring performance. The shared public fixture key is intentionally not a secret. A signed-looking receipt can still express a false or incomplete proposition.

## Goal and prerequisites

Explain why applicable evidence can avoid execution, why authentic evidence can be inapplicable, why an incomplete inventory can yield false admission, and why even sufficient technical evidence does not grant decision authority. Use Python 3.10 or later, standard library only. No external service, account, package installation, Git mutation or hosted CI required. Run from this lab directory in a trusted checkout, or copy the two files into a disposable directory.

    python harbor_lab.py
    python -m py_compile harbor_lab.py

The program prints a JSON report and raises an error if an expected control result differs. It contains a deliberately exposed false admission. Successful completion of the lab therefore does not mean its candidate mechanism is safe. Compare the JSON output with [the retained output](harbor_lab_expected.json), for example:

    python -c "import json, subprocess, sys; a=json.loads(subprocess.check_output([sys.executable,'harbor_lab.py'])); b=json.load(open('harbor_lab_expected.json',encoding='utf-8')); sys.exit(0 if a==b else 1)"

Use a disposable copy for exercises. Do not use its public HMAC key, boolean authority, dependency inventory or predicates as real admission mechanisms.

## Before running

Predict the execution count, technical qualification and admission of each scenario. Distinguish the synthetic full-run reference from an independently established correct oracle. Both routes share the same fixture detector implementation; the comparison is not independent peer verification.

| Scenario group | Predicted mechanism to investigate |
|---|---|
| Unchanged input | Exact receipt matches can avoid all four executions. |
| Component or schema faults | Relevant projections invalidate receipts; fresh detectors expose the fault. |
| Target, oracle, epoch changes | Identity changes invalidate matching projections; abstract execution can be required. |
| Missing, tampered or malformed receipt | Reject the receipt and acquire fresh evidence. |
| Unknown inventory | Run the full fixture; do not infer that a real unknown closure is safe. |
| Authority missing | Technical PASS may coexist with HOLD. |
| Hidden dependency | Internally consistent authenticated projections may omit a real influence. |

The fixture represents a target, oracle and epoch as values; changing them tests key invalidation, not actual native execution, oracle equivalence or revocation protocols. The full route is adequate only by construction. The fixture's detector predicates are deliberately small and do not model the entire Harbor Dispatch product. There is no claim of distributed effect safety, secure key management, independent producer identity or actual freshness enforcement.

## Run and interpret

The reference output contains fifteen expected scenarios. Fourteen agree with the full fixture's admission decision. One, hidden_dependency, deliberately admits a changed shared schema because every receipt projection omits that input. The full fixture detects the fault and holds. This is a counterexample to the claim that authenticated records alone suffice.

Check missing, tampered and malformed receipts: none is trusted. The output distinguishes absent evidence from an integrity anomaly that requires investigation. The fresh fixture detector passes in each constructed case, but its ADMIT result is not authority to ignore a real security incident. In target_changed and oracle_changed, the rerun is explicitly flagged as insensitive to the changed semantics: no native target or revised oracle equivalence is established. Compare authority_missing: zero detector executions, technical PASS, admission HOLD. No repeated technical check supplies the missing permission.

The five economic results are deterministic constructed arithmetic: 2000 baseline, 1840 favorable alternative, 2115 early fallback, 2240 late fallback, ten eligible substitutions to break even. These are not runtime measurements or financial ROI.

## Exercises and completion criteria

1. Remove the schema input from only the Windows projection and construct an actual Windows-specific hidden influence in a disposable copy. Predict which other detector might still catch a shared fault. Explain why whole-portfolio agreement does not prove each obligation is preserved.
2. For the hidden_dependency case, set inventory_known to False. Update the expected disposition and execution count, and the control in `main()` that expects exactly one exposed false admission, then run the lab and explain why the four fresh fixture executions now hold. Explain separately why a real full route needs an adequate oracle and target.
3. Change the fixture authority to False for an otherwise eligible case and verify that technical qualification and admission differ. Describe a real authority/effect boundary that this boolean cannot simulate.
4. Vary the cost function in a disposable copy, update its expected arithmetic and find a condition where no eligible volume in twenty candidates breaks even. Explain why removing mandatory evidence is not an economic option.

Exercises are proposed reader tasks, not author-run successor tests. To finish, retain your output and change diff, explain the deliberately adverse result, separate technical evidence from permission, and identify the assumption responsible for the economic reversal. Actual learner assessment is open.

## Instructor notes

1. If only one projection omits schema, a fresh detector for any other affected obligation can still force HOLD. A distinct Windows-only input, however, can escape if only that detector consumes it and its projection omits it. Check per-obligation applicability, not just aggregate parity.
2. With inventory_known false, the incomplete projections are bypassed. All four synthetic detectors execute against schema=0 and HOLD. In a real system, neither the full roster nor oracle adequacy follows from the fallback label.
3. With valid receipts and authority=false, qualification can be PASS while admission is HOLD. The effect needs current permission, not a redundant test.
4. At 20 eligible substitutions, the maximum gross saving is 20 × (100 − 45) = 1100 units. If fixed transition plus maintenance exceeds 1100, none breaks even under the stated costs. Equality is not a strict benefit.

A passing baseline replay is a determinism and expected-output check, not independent model validation. The notes explain predicted outcomes; learner modifications still need their own verification.

[Source](harbor_lab.py) · [Expected output](harbor_lab_expected.json) · [Case](../harbor-dispatch-case.md) · [Contents](../../README.md)

Next: [Laboratory 2 — Qualification cadence and capacity](cadence.md).
