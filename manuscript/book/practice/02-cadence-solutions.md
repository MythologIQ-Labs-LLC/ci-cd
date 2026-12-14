# Chapter 2: Worked solutions and feedback

## Exercise 1. Calculate batch cost

A clean group of four costs 10 + 2×4 = 18 units. A failed group costs 18 initially, 4×12 = 48 for individual isolation and 18 for the full retry: 84 total. Add a clean second group of 18 to obtain 102 units. This agrees with the original enumeration's one-fault, setup-ten, batch-four cell. Repair itself is assumed cost-free in this model. A different isolation algorithm or imperfect repair changes the result.

## Exercise 2. Explain a ranking reversal

The clustered faults all fall in one four-member group; the dispersed faults touch both groups. Isolation and retry are charged per affected group. At setup ten, four clustered faults favor groups of four (102 units) while dispersed faults favor singletons (144 units). Recover the actual workload, dependency interactions, fault distribution, setup and isolation/repair costs, capacity, first useful feedback and relevant mandatory obligations. Same prevalence is not sufficient.

## Exercise 3. Bound feedback delay

The four waits are 15, 10, 5 and 0 minutes, with a mean of 7.5. Queueing, actual verification, integration conflicts, repair and admission are not included. Some of those intervals overlap. Actual lead time needs the event graph or comparable observed start and end boundaries.

## Exercise 4. Challenge a speculative receipt

The original result refers to the predicted prefix, not necessarily the repaired integration subject. Recheck actual identity, affected obligations, input and context equivalence, oracle and authority. If the repair invalidates a required proposition, obtain fresh evidence. Reuse may still be permissible for demonstrably unaffected propositions, but not by assuming that the earlier green status applies to the repaired prefix. A changed identity is a trigger for investigation, not proof every prior observation is useless.

## Exercise 5. Account for a cancelled campaign

835 seconds = 13 minutes 55 seconds. Adding 573 minutes yields 586 minutes 55 seconds. The cancelled share is about 97.6%. These are selected historically reported costs, not complete allocation/billing. The earlier attempt was cancelled and its successful counterfactual unobserved. Base, workflows and qualified baseline availability changed. The full fallback was legitimate under its original evidence conditions. Do not add the separate selected log spans to these reported quantities.

## Exercise 6. Evaluate an adaptive policy

The specific heuristic failed to dominate fixed grouping in many constructed cells; in 110 of 192 paired eligible cases, fixed grouping was no worse on occupancy and makespan and better on at least one. This refutes a universal advantage for that heuristic in the tested model. It does not refute all adaptive policies or provide an empirical probability of losing. The 128 cells lacking any eligible alternative must remain visible, rather than award a winner to an unsafe route. The 192 paired cells and 128 no-eligible cells refer to different denominators; do not add or subtract them to invent an overall performance percentage. Other unmeasured lifecycle dimensions could change an eligible ranking.

## Exercise 7. Interpret an uncovered interval

The interval between selected timestamped log records is observed. Its cause, actual allocated runner state, and avoidable portion are not. Retrieve attempt-complete event timestamps, job eligibility and dependency state, runner assignment/start records, service events and logging boundaries. Distinguish a job waiting to become eligible from an eligible job waiting for capacity. Preserve unknown cause if the necessary events cannot be recovered.

## Exercise 8. Find the experimental flaw and repair the comparison

Fault placement and detector eligibility are perfectly aligned in the original dispersed treatment. Moving the detector to odd IDs changes its realized sensitivity from four of four to zero of four without changing the candidate sequence or fault prevalence. A fair sensitivity exercise varies placement and detected subset independently.

For fixed groups, scope costs 24 units and each completely prevented failure cycle saves 42. If all four faults occupy one group and one remains undetected, no cycle disappears; the cost delta is +24. If the four faults span two groups and only one remains undetected, the other group avoids its failure cycle; the delta is 24 − 42 = −18. If all four faults are caught and span both groups, the delta is −60.

A common wrong answer multiplies the number of detected faults by 42. The cost is incurred per affected group, not per defect. Elapsed time additionally depends on arrival order, runner availability, repair and serialized review. The model's complete final detector, certain repairs, fixed group size, absent false positives and stipulated costs limit transfer.

For the optional lab, run section B of [Laboratory 2](labs/cadence.md) (Python standard library, no hosted CI). It enumerates the same fixed-group arithmetic offline and should report 68, 474 and 578 of 1,120 cells for the −60, −18 and +24 deltas. Do not treat these counts as estimated probabilities. The original scheduling harness behind the chapter's elapsed-time extrema is kept with the withheld research materials and is not part of this edition, so those extrema are reported rather than reproducible here.

## Exercise 9. Read a matched-obligation comparison

Batches of four, one slot in use. The first batch, changes 1 to 4, runs from minute 0 to 18 (10 + 2×4) and fails because change 2 is faulty. Isolation tests each member alone on the current base, in order, at 12 units each: change 1 (minutes 18 to 30, delivered), change 2 (30 to 42, held), change 3 (42 to 54) and change 4 (54 to 66). The second batch, changes 5 to 8, runs from 66 to 84 and passes. Work is 18 + 48 + 18 = 84 over six runs, and because only one run is ever active the makespan is also 84. The decision times 30, 42, 54, 66 and four at 84 give a mean latency of 528 / 8 = 66. Nothing is retried; the held change is counted, not dropped, so 7 delivered plus 1 held equals 8 offered.

Speculation with three slots starts change 1 on the empty prefix, change 2 on prefix 1 and change 3 on the predicted prefix 1+2, all from minute 0 to 12. At minute 12 change 1 is delivered and change 2 fails and is held. The completed run for change 3 assumed a prefix containing change 2, which is no longer the base, so it is discarded: those are the 12 discarded units. Changes 3, 4 and 5 then run on the new predicted prefixes 1, 1+3 and 1+3+4 from 12 to 24, all of which hold, and changes 6, 7 and 8 from 24 to 36. Nine runs of 12 units give 108. Speculation is favored because no treatment in the cell is at least as good on all three measures: its makespan of 36 and mean latency of 25.5 are the lowest in the cell, and only its work is higher.

The cell's vectors (work / makespan / mean latency) are serial 96 / 96 / 54, batch of two 80 / 80 / 57.5, batch of four 84 / 84 / 66, batch of eight 122 / 122 / 80 and speculative 108 / 36 / 25.5. Serial is not lowest on any measure, but the batch of two, which beats it on work and makespan, has a higher latency, and speculation, which beats it on makespan and latency, uses more work. No single treatment dominates it, so it is favored. Favored means not dominated, not best. Batches of four and eight are dominated by the batch of two and are disfavored.

Check these against the retained output: in [the raw results](../../../proofs/results/cadence-treatments.json), find the cell with `"workload": "W3-bursty-one-fault"`, `"setup": 10` and `"capacity": 3`. Its rows give `work`, `discarded_work`, `discarded_runs`, `runs`, `makespan` and `mean_latency`, and its `comparison` gives the status of each treatment.

Before carrying either conclusion over, measure your actual setup and per-change run costs, how faults cluster in your queue (in the dispersed workload W4 every batch size is disfavored), what an extra concurrent run costs, since discarded speculative work is real runner time, and how your provider forms, ejects, retries and cancels merge groups. The model's perfect final check, ejection without repair, stipulated costs and eight-change workloads all limit transfer.

## Self-assessment

A strong response preserves the applicable evidence and authority boundary, distinguishes actual observations from modeled ones, and uses the correct denominators and timing units. It should permit legitimate reuse, full fallback, or no change when justified. Returning HOLD for every case is not evidence of diagnostic competence.

[Return to Chapter 2](../chapters/02-qualification-cadence.md)
