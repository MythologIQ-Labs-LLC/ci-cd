# Chapter 8: Worked solutions and feedback

## Exercise 1. Reconcile an invoice

The allocated portions conserve the 1,000-cent line; they are not additional charges. The known signed subtotal is 800 cents. An alias may duplicate the event despite a unique key; establish trusted source identity and completeness. A missing signed credit can lower the total below the known subtotal. Use justified bounds or leave the total unresolved.

## Exercise 2. Compare time views

Two simultaneous ten-minute jobs occupy twenty aggregate job-minutes and span ten elapsed minutes. Under the stipulated rounding contract, two 61-second jobs meter four minutes; one 122-second job meters three. Actual billing needs runner class, applicable contract, allowances, credits and other charges. Combining jobs must also preserve obligations and real execution behavior.

## Exercise 3. Identify the portfolio constraint

Independent-first takes four units, then producer three and consumer two, finishing the consumer at nine. Producer-first finishes the consumer at five, then independent at nine. Both have nine units of work and the same makespan. Consumer urgency, independent deadlines, dependency and legitimate authority can change the preference. This example assumes one nonpreemptive resource and no added coordination cost.

## Exercise 4. Evaluate guarded reuse

22/90≈24.44% fewer calls. Guarded reuse nevertheless has much greater measured wall duration in the cheap-detector fixture, because validation overhead dominates. The naive mechanism incorrectly admits four constructed decisions and cannot be compared as equal assurance. The expensive-detector follow-up reverses the ranking at selected loads, not a measured production crossover.

## Exercise 5. Preserve quota feasibility

Required-first spends three units in the middle window, leaving one, insufficient for either two-unit optional action. Optional-first spends all four and leaves the mandatory action held. If each window has only two units, the required indivisible action cannot execute under these conditions. An authorized equivalent fallback, resource change or hold is needed. A new priority policy alone cannot solve infeasibility.

## Exercise 6. Price optional assurance

0.02×0.6×1,000−10=2 units of expected gain. At p=0.005 the result is 3−10=−7. These are constructed scenario values. A mandatory control cannot be removed based on this calculation; compare only alternative mechanisms establishing the same applicable obligation and authority.

## Exercise 7. Compare loss objectives

First expected loss is 0.01×1,000=10; worst-five-percent mean is 1,000×0.01/0.05=200. The fixed-cost alternative has expected and tail loss 15. The expected objective prefers the first; tail protection prefers the second. Select legitimate risk objectives and preserve hard constraints; neither metric authorizes a prohibited loss.

## Exercise 8. Challenge duplicated activity

Identify actual checkout and effective inputs, event and policy context, detector, oracle, target, attempt, trust and required consumer. Demonstrate that the retained route establishes every required proposition and is authorized as a replacement. Same labels and head metadata do not prove that. The 235 seconds describe two observed occupied intervals, not an avoided-cost counterfactual or invoice.

## Exercise 9. Evaluate migration

At two years, net is −80−20+2×30=−40; at four years, −80−20+4×30=20. The calculation assumes savings begin in year one and that overlap is an extra cost, with no delay or residual obligation. Incompatible state or required authority can make the route ineligible; additional recovery, maintenance, delayed benefits, overlapping capacity or an unavailable substitute can reverse the financial ranking. Evaluate actual lifecycle and exit conditions.

## Exercise 10. Decide whether to investigate further

Identify the actual bottleneck and incumbent, pin equivalent offered scope and applicable obligations, and compare a simple fixed alternative with the proposed scheduler on relevant positive and adverse cases. Measure useful completions, ready/blocked wait, costs of coordination and maintenance, unfinished demand and the displaced workload. Determine which plausible cost or outcome would change the decision. Native equivalence, actual resource and labor measurements and authority remain unresolved until established. No live change is authorized by a model.

## Exercise 11. Price reuse per qualified outcome

Per obligation, reuse costs 0.8×1 + 0.2×(6+1) = 2.2; across ten obligations that is 22, plus 2 maintenance, so 24 per change against 60 for the full route. Reuse equals full when 10(h + 7(1−h)) + 2 = 60, that is 72 − 60h = 60, so h = 1/5. At an obligation cost of 1, reuse costs 10(h + 2(1−h)) + 2 = 22 − 10h: 14 at h = 0.8 against 10, and still 12 at h = 1. Validation and maintenance alone exceed the work avoided, so reuse is never cheaper in this model. These are scenarios M1, M2 and M3 in the [raw output](../../../proofs/results/lifecycle-economics.json), and the rows `0.20,6,60,60.00,0.00` and `1.00,1,10,12.00,2.00` of the [sweep](../../../proofs/results/lifecycle-economics-sweep.csv).

The workload costs 18×60 + 4×60 + 2×30 = 1,380 units, or 1,380/18 = 230/3 ≈ 76.67 per qualified outcome (M6). Dividing the 1,320 units spent on the 22 attempts that finished by those 22 attempts gives 60, the full-route price, which treats each failure as an outcome and drops the holds; dividing 1,320 by the 18 qualified outcomes gives 220/3, which drops only the holds. The tests check both wrong values as planted defects (`test_defect_values_worked_by_hand`).

If maintenance has not been measured, report the reuse cost as indeterminate, as M7 does. Treating it as zero gives 22 per change and makes reuse look cheaper by exactly the missing amount; any maintenance also raises the break-even hit rate. The 51 metered minutes apply the chapter's illustrative per-job rounding to 223 recorded job-seconds. The jobs ran on standard runners for a public repository, which the program owner reports are not billed, and no invoice was inspected, so the figure says nothing about an actual charge. All values here are stipulated units in a constructed model, not prices or savings.

## Self-assessment

A sound answer preserves feasibility before ranking, uses compatible units and accurate denominators, and distinguishes accounting identity from authority and provenance. It retains missing outcomes, ties and legitimate no-change decisions.

[Return to Chapter 8](../chapters/08-lifecycle-portfolio-economics.md)
