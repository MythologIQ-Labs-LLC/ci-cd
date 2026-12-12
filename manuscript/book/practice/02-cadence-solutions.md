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

For the optional lab, from the research root run the following command (Node.js, no dependencies, no hosted CI):

~~~sh
node experiments/02-cadence-f01.mjs > cadence-f01-local.json
~~~

Compare the original reproduction record with the selected row in the chapter. Inspect the summary for three runners, repair delay twelve, group review, fixed mode. The extrema in the chapter are the expected results. Do not treat counts in the summary as estimated probabilities. The author's successor execution used a V8 tool runtime; standalone Node CLI verification remains a separate qualification step.

## Self-assessment

A strong response preserves the applicable evidence and authority boundary, distinguishes actual observations from modeled ones, and uses the correct denominators and timing units. It should permit legitimate reuse, full fallback, or no change when justified. Returning HOLD for every case is not evidence of diagnostic competence.

[Return to Chapter 2](../chapters/02-qualification-cadence.md)
