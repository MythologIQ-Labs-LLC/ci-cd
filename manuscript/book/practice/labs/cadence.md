# Laboratory 2: Qualification cadence and capacity

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

*Executable instructional model*

Use alongside [Harbor Dispatch decisions 2, 4 and 8](../harbor-dispatch-case.md), [Chapter 2](../../chapters/02-qualification-cadence.md) and [Chapter 4](../../chapters/04-agentic-development-saturation.md). This is a deterministic virtual-time model, not a benchmark or provider simulation. All times, capacities, fault placements and repair costs are constructed. Its three submodels are intentionally separate: do not combine their populations, virtual times or outcomes.

## Run offline

Python 3.10+ standard library only. In this directory:

    python cadence_lab.py
    python -m py_compile cadence_lab.py

Compare semantic JSON against [the retained output](cadence_lab_expected.json):

    python -c "import json, subprocess, sys; a=json.loads(subprocess.check_output([sys.executable,'cadence_lab.py'])); b=json.load(open('cadence_lab_expected.json',encoding='utf-8')); sys.exit(0 if a==b else 1)"

No credentials, actual runners, repository mutation or external services are required.

## A. Batch formation and finite worker capacity

Eight independent implementation-ready candidates arrive at virtual minutes 0, 5, ..., 35. A complete FIFO batch of b candidates requires 20 + 2b minutes on one worker. Workers are identical and initially idle; groups qualify independently and their admission is stipulated at completion (no ordering constraint, separate review, fault, abandonment or authority delay). The model cannot establish that these assumptions hold in a real system.

Predict which batch size minimizes total work and which minimizes mean arrival-to-admission time before running.

| Workers | Batch | Total worker-minutes | Campaign makespan (min) | Mean lead (min) |
|---:|---:|---:|---:|---:|
| 1 | 1 | 176 | 176 | 81.5 |
| 1 | 2 | 96 | 101 | 47.5 |
| 1 | 4 | 56 | 71 | 39.5 |
| 1 | 8 | 36 | 71 | 53.5 |
| 3 | 1 | 176 | 71 | 28.125 |
| 3 | 2 | 96 | 59 | 26.5 |
| 3 | 4 | 56 | 63 | 35.5 |
| 3 | 8 | 36 | 71 | 53.5 |

Makespan is measured from the first offered arrival at minute zero, including formation; the execution envelope starts at the first job start. For three workers and size two, the envelope is 54 minutes, not 59. Aggregate work is 96 worker-minutes, busy union 54 minutes and overlap excess 42 worker-minutes. The model records all eight admissions by construction. No real cost, critical path or billed usage follows. Size eight minimizes work, but size four minimizes mean lead on one worker and size two does on three. Parallel workers do not reduce work in this clean model.

## B. Early diagnosis can add or avoid work

This separately executes the fixed-group arithmetic taught in Chapter 2, not the full scheduling experiment or a new empirical investigation. There are two groups of four, exactly four planted faulty items, and 70 possible placements. Enumerate the 16 detected subsets of each placement, including none and all. Initial full qualification costs 28 units per group, and each initially affected group incurs 42 extra units for isolation and repeat. Early diagnostics cost 24 units across eight items; detected faults are stipulated to be repaired before the first full execution, without additional repair cost. All outstanding faults are subsequently repaired. No speculation, authority difference or timing model is included.

If G initially affected groups become entirely fault-free before full execution, the incremental modeled work is 24 − 42G.

| Incremental work | Constructed placements/subsets |
|---:|---:|
| −60 | 68 |
| −18 | 474 |
| +24 | 578 |
| Total | 1120 |

Early diagnosis is cheaper in 542/1120 and more expensive in 578/1120 enumerated cells. These are counts of design cells, not estimated production probabilities. Merely detecting some faults does not guarantee avoiding the later isolation/retry for an entire group. No claim about elapsed time follows from this arithmetic. These cells overlap the Chapter 2 constructed design family; do not count them as additional independent research evidence.

## C. Unique scope and queue saturation

The separate stock-flow model accepts a fixed number of unique candidates per day for five days, services up to its same-day admission capacity, and retains all unfinished items. Initial inventory is zero; there are no faults, holds or abandonment. It illustrates an ideal service bound, not the twenty-candidate Harbor Dispatch case with two actual stipulated holds.

| Arrivals/day | Capacity/day | Offered | Admitted | Unfinished |
|---:|---:|---:|---:|---:|
| 4 | 4 | 20 | 20 | 0 |
| 8 | 4 | 40 | 20 | 20 |
| 8 | 6 | 40 | 30 | 10 |
| 8 | 8 | 40 | 40 | 0 |

Doubling generation without increasing downstream service creates inventory rather than delivery. Service here is idealized, not guaranteed in a real system.

## Exercises and completion

Work in a disposable copy.

1. Change arrival interval and setup cost. Predict the best batch for work and lead time; update controls and compare.
2. Contrast detection of two faults in different groups with both faults in one fully affected group; state the fault placement.
3. Add an authority hold without erasing unfinished scope; distinguish throughput from capacity.

Record changes, outcomes and assumptions. The modified reader variants are not prequalified.

A satisfactory explanation separates model assumptions from observed execution of the model, resource occupation from latency, and unique offered scope from completed attempts. It identifies a positive and an adverse case without waiving required qualification.

## Instructor notes

1. For example, if setup is zero and arrivals remain five minutes apart, work is 16 minutes for every batch size; with idle capacity, size one avoids formation delay. Recompute the queue when arrivals overlap or capacity changes. Do not assume the original optimum persists.
2. With two groups each containing two faults, detecting one in each eliminates no affected group (increment +24). Detecting both faults in one group eliminates one (increment −18). The difference is complete group repair, not the raw number detected.
3. With four offers/day and capacity four, a one-day authority hold on all four produces four unfinished items. If capacity remains four and arrivals continue at four/day, the backlog cannot drain without additional service or an explicit withdrawal. A hold is not a delivered unit.

A passing baseline replay is a determinism and expected-output check, not independent model validation. The notes explain predicted outcomes; learner modifications still need their own verification.

[Source](cadence_lab.py) · [Expected output](cadence_lab_expected.json) · [Lab 1](assurance.md) · [Contents](../../README.md)

Next: [Laboratory 3 — Execution environment equivalence](environment.md).
