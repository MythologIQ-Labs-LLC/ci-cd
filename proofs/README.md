# Constructed proofs and demonstrations

Run `python proofs/patterns.py all` from the repository root with Python 3.10+; no package installation or credentials are needed. Each named scenario checks a positive and a negative condition or compares explicit constructed values. These explicit runtime checks establish the stated fixture behavior, not formal correctness, empirical generalization, actual GitHub scheduling behavior or reproduction of the manuscript's reported campaigns. They use new synthetic data and do not read any private research corpus.

Run `python -m unittest discover -s proofs -p test_patterns.py` for the offline regression suite. It checks normal/optimized output parity and injects a defective implementation into each named demonstration, requiring failure in both modes. This does not qualify hosted workflows.

To develop a new proof, state the claim, input identity, oracle and adverse cases before implementation. Record actual output, execution environment, exact revision, and limitations. For a provider-specific proposition, capture a separately authorized hosted run and distinguish the fixture result from real platform behavior. No hosted run is required to read or run these local examples.

The five [manuscript laboratories](../manuscript/book/README.md#practice-and-synthesis) are separate teaching fixtures. Their expected outputs do not validate historical observations or the new workflow templates.

The shadow-comparison example uses `python proofs/shadow_compare.py incumbent` and `python proofs/shadow_compare.py candidate` to emit separate constructed observation rosters. The comparison consumes both through `INCUMBENT` and `CANDIDATE` environment variables. Run `python -m unittest discover -s proofs -p test_shadow_compare.py` to verify matching, divergent and malformed observation handling in normal and optimized modes. A successful comparison means the report was produced, not that policy transfer is authorized.

## Complete local verification (R03)

Run `python proofs/verify_local.py` from the repository root to execute every proof, regression suite and laboratory in normal and optimized mode, compare outputs with the retained JSON, and check the workflow templates. It prints a JSON receipt with exact source identities. `python proofs/check_workflows.py` runs the template checks alone and needs PyYAML; without it the check reports NOT_RUN. See the [reproduction procedure](../docs/reproduction.md) for what each check detects and the template qualification register.

## Interval accounting (Chapters 2 and 8)

Run `python proofs/intervals.py` and `python -m unittest discover -s proofs -p test_intervals.py`. A sweep-line implementation is compared with unit-slot enumeration over 1,110 ordered rosters of one to three intervals, plus five invalid rosters. The finite constructed fixture establishes the arithmetic within this tested domain; it does not reconstruct historical job records or measure real billing. The workflow template remains inactive.

## Input consumption binding (Chapters 3 and 6)

Run `python proofs/input_binding.py` and `python -m unittest discover -s proofs -p test_input_binding.py`. Fifteen controlled trials distinguish pinned-input misbinding from live-state staleness. See the [research supplement](../manuscript/book/reference/03-input-consumption-binding.md) and [recorded output](results/input-binding.json).

## Multi-file snapshot coherence (Chapter 3, R06)

Run `python proofs/snapshot_coherence.py --exploratory` and `python -m unittest discover -s proofs -p test_snapshot_coherence.py`. Two related files and a manifest are written by a deterministic, non-atomic writer while four capture mechanisms read them: sequential capture, pre/post validation, manifest-bound generation capture and a conservative hold. Nine schedules were [pre-registered](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/11) before implementation; the test compares the run with that table and never edits it. Mixed-generation acceptance, misattributed subject, staleness at admission and holds of valid input are counted separately. An independent literal oracle flags every mixed acceptance. One exploratory schedule, added after the registered run and reported separately, shows a same-label tamper that reaches the output under sequential capture and pre/post validation. There is no real concurrency, filesystem or cache model, and sequential hashing is not an atomic snapshot. The single-file experiment above is unchanged. See the [recorded output](results/snapshot-coherence.json).

## Detector overlap and common-mode false success (Chapter 1, R04)

Run `python proofs/detector_overlap.py` and `python -m unittest discover -s proofs -p test_detector_overlap.py`. One obligation, Euclidean division on 150 inputs, is checked against six producer variants (450 faulty and 450 legitimate combinations) by five portfolios built from an equality check, a second separately written equality check, a bounds check, a brute-force reference and a reference with a planted rounding error. Predictions were [pre-registered](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/9) and the test compares, never edits, them. Two equality checks miss 179 faulty combinations together (common-mode false success); equality plus bounds decides every combination exactly as the full portfolio does (legitimate simplification, as the uniqueness proof in Chapter 1 predicts); the flawed reference misses one fault class and refuses 244 correct results. A skipped mandatory detector holds every combination as unknown. Missing producer output is held by error, not by a semantic finding. The same author wrote producers, detectors and truth; nothing here estimates fault frequency, production detection rates or timing. See the [recorded output](results/detector-overlap.json).

## Qualification cadence treatments (Chapter 2, R05)

Run `python proofs/cadence_treatments.py` and `python -m unittest discover -s proofs -p test_cadence_treatments.py`. A deterministic virtual-time scheduler compares serial, batch (2, 4, 8), speculative and supersession treatments over five predeclared workloads (sparse, bursty, one fault, dispersed faults, a superseded revision), three setup costs and two capacities: 30 cells. Every treatment must deliver every clean current change, hold every faulty one and admit only on a run of its exact prefix; offered changes must equal delivered plus held plus superseded. Each cell reports which treatments are favored or disfavored on aggregate work, makespan and mean decision latency, and no treatment is required to win. Eight cells were worked out by hand and [pre-registered](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/10) as an independent oracle. Quantities are virtual minutes and execution units, not runner-minutes, bills or measured queue time; faulty changes are ejected rather than repaired. See the [recorded output](results/cadence-treatments.json).
