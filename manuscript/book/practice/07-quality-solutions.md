# Chapter 7: Worked solutions and feedback

## Exercise 1. Distinguish delivery endpoints

Publication and the scoped source test are established under the stated evidence. Actual installation or availability of the required optional component remains missing. Read back the identified release asset and exercise the intended clean consumer acquisition and installation route, including relevant error behavior. A published asset is not proof of installation or a useful task. Preserve channel, target and version identity.

## Exercise 2. Add an oracle, not just a rerun

Assert the expected semantic price against a justified reference and inspect durable state to establish exactly one appropriate record for a permitted transaction. Reuse admissible observations if they contain these data; otherwise collect them in a relevant execution. A health/status result and selected line execution do not distinguish the defects. Include correct and benign variations so a detector that rejects all inputs does not receive credit.

## Exercise 3. Model containment

100 × 0.10 × 0.5 × 4 = 20 expected harmful requests under the stipulated constant model, compared with 200 under full exposure and identical conditions. A shared dependency can harm incumbent traffic as well, invalidating the candidate-only exposure fraction. Determine actual reach and effects, including after stop; these are expected requests, not unique people or an empirical forecast.

## Exercise 4. Compare exposure policies

No. In the blind fixture every candidate-exposed request is harmful; cumulative exposure differs. Report candidate-exposed, incumbent-served and offered demand, shadow work, affected requests, correct incremental candidate journeys and any continued effects. The clean case also has different successful candidate volumes. A lower absolute harmful count is a useful scoped observation, not proof of higher candidate quality.

## Exercise 5. Interpret zero events

1−0.05^(1/1000) is approximately 0.00299125, or 0.299%. This is a one-sided bound under the specified independent fixed sample and perfect detection assumptions. An excluded cohort has no observed support; unknown or zero sensitivity prevents a useful calibrated harm bound. Real dependencies, adaptive stopping and missingness require a different justified analysis.

## Exercise 6. Challenge sequential monitoring

The probability of ever crossing any of the five thresholds is not the probability of crossing a single terminal threshold. Repeated testing creates more opportunities for a false stop. The finite model explicitly propagates the joint sequence; the Bonferroni allocation reduces false stops but changes sensitivity and timing. Real control uncertainty, correlation, delay, assignment and multiple metrics must be incorporated in the validated monitoring rule.

## Exercise 7. Diagnose missing telemetry

At least 800 and at most 1,000 offered journeys could have succeeded, so the candidate success fraction is in [0.8,1]. The incumbent's observed complete rate is 0.9. The comparison is not identified. The constructed research example assigns all missing outcomes failure, producing an actual 80%, but that assignment is not evidence about an unknown real population. Recover missing observations or use justified bounds.

## Exercise 8. Test recovery

Recovery is incomplete if the obligation includes preservation of that legitimate row. Integrity checking establishes internal consistency, not completeness. Verify required data and external effects against the accepted recovery point, compatible schema and artifact, real user journeys, loss/duplicate reconciliation and residual harm. A legitimate compensating action or fix-forward may be needed; do not assume either is authorized or always preferable.

## Exercise 9. Evaluate a proposed release improvement

Define equivalent exact scope, actual subject, target, required evidence, authority and offered workload. Compare actual incumbent and candidate routes using the same intended user journey, cohort and observation horizon; retain missing and cancelled demand, runtime and labor, billing, maintenance, exposure, stop and recovery consequences. Verify correct output, durable state and relevant hazards. A cheaper candidate with missing mandatory installed or operational acceptance is ineligible, and an eligible alternative whose benefit is offset by observed maintenance or user loss can justify no change. No live rollout is authorized by this exercise.

## Exercise 10. Read the rollback back

In both cases the rollback did what it asked for: the readback shows the prior route with candidate weight 0. Recovery also requires a clean verification stage and no corrupt rows, and each case fails one of those.

In D3 the readback shows schema version 3. The contract migration renamed the column the prior version writes, so the prior version cannot write at all; the verification stage after rollback recorded 100 errors in 100 requests. The same mismatch explains the canary: at 10% the candidate received 10 requests and wrote them successfully (candidate errors 0), while the prior version's 90 requests all failed. The harm fell on incumbent traffic because the schema is shared by both versions, so the candidate-only exposure model does not apply. Only 10 orders were added to the 20 seeded rows, which is why the readback shows 30 rows with sum 670.

In D8a the canary recorded 0 errors, so health was green, but the integrity readback found 10 rows that break `amount = id mod 1000`. Rolling the route back stopped new corrupt writes; all 100 verification requests succeeded, yet the readback after them still shows 10 corrupt rows among 220. Not recovered.

A recovery check that looks only at the route reports both D3 and D8a as recovered; `test_route_only_recovery_is_caught` requires exactly those two cases to change. Certifying from the rollback job's exit status also reports both as recovered.

D8b restored a snapshot taken before the rollout. The readback shows 0 corrupt rows and the prior route, and the verification stage was clean, so it is recovered. The cost is recorded as `lost_legitimate_writes`: 90, the prior version's successful canary writes, which the restore removed along with the 10 corrupt ones. The final 120 rows with sum 5260 are the 20 seeded rows plus the 100 verification writes. Whether that loss is acceptable depends on the recovery-point obligation, not on the restore succeeding. For D3, the fixture supports a different remedy: an expand migration that the prior version tolerates, as in D1, so that rollback remains possible.

**Common mistake:** treating a rollback that exited 0, or a route that reads back as the prior version, as recovery, and forgetting that a restore which removes corrupt rows also removes legitimate ones.

## Self-assessment

A sound answer distinguishes a detector result from the intended product outcome, identifies the correct population and authority, and permits both favorable and adverse results. It does not mistake lack of an alarm for lack of harm, or an internally consistent backup for complete recovery.

[Return to Chapter 7](../chapters/07-product-quality.md)
