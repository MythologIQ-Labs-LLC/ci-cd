# Chapter 5: Worked solutions and feedback

## Exercise 1. Calculate break-even

The per-event benefit net of operation is six units, so 120/6=20 events tie. At thirty events, 30×6−120=60 units of modeled net benefit. When operation rises to ten units, the incremental per-event benefit is zero and the fixed 120 cannot be recovered. The model does not authorize a route that loses mandatory assurance; actual cost and workload require evidence.

## Exercise 2. Diagnose occupied waiting

The consumers need an artifact, while the producer needs a slot held by the consumers. Faster post-artifact computation cannot free a slot before the artifact exists. Defer consumer allocation until a valid producer outcome is available, or use another eligible route. Preserve exact artifact subject/provenance and mandatory producer and consumer verification, including failure or missing-artifact propagation. Do not report a deferred or skipped obligation as passed. The constructed cycle does not prove every real provider wait deadlocks.

## Exercise 3. Compare speculative integration

Work increases by (776−512)/512=51.5625%. Elapsed decreases by (192−125)/192≈34.90%. Both are constructed integration-stage measures, with constant precheck work excluded from elapsed. Real resource valuation, latency benefit, completed scope, stale evidence, actual assurance and lifecycle cost decide preference. Neither percentage is a dollar saving.

## Exercise 4. Challenge a shared mapping

Both consumers agree on the same erroneous required set. The gate can validate roster consistency without detecting that the mapping is incomplete. Use a separately justified obligation floor or reference and challenge the mapping with a planted omission. Also test legitimate scoped routes and valid non-required skips so that rejecting everything is not mistaken for correctness. The fixture cannot authenticate real repository policy by itself.

## Exercise 5. Interpret refusal and retry

The observed later jobs report refusal as failure and the selected cohort occupies less time on average. Actual delivery, causal savings, current authority and billing remain unestablished. A retry can be justified for a classified transient failure or a legitimate changed-base race under the applicable authority. Persistent refusal with unchanged conditions calls for terminal disposition or an authorized remedy, not indefinite repetition.

## Exercise 6. Recover after lost acknowledgement

Read-only reconciliation may locate the already committed effect without authorizing another mutation. An idempotent same-intent request must not duplicate that effect; under the fixture's revoked authority it is refused as a mutation. A new intended effect requires current applicable authority. A stale mirror may accept old authority despite an external revocation, even if its local transaction is atomic. Establish the destination's authority contract before relying on a fence.

## Exercise 7. Plan a compatible rollback

The restored reader must understand relevant existing state and mandatory proof, preserve normalized intent and effect inventory, retain monotone authority and prevent old or unauthorized writers. Where compatible interpretation or destination fencing is unavailable, hold mutations and reconcile. Already committed external effects may require legitimate compensation rather than code reversal. A supported local old-reader switch is not proof that a production rollback is safe.

## Exercise 8. Evaluate operator evidence

Identical observable fields cannot support different deterministic actions without additional information. The wrong oracle requires independent challenge or another justified source, not merely a different presentation. Compare the existing and proposed views on matched positive and adverse tasks, measure correct next actions, time, active effort, safe abstention and recovery. Account for familiarity and unfinished tasks. The fixture's lower error bound is not an observed operator error rate.

## Exercise 9. Read a retry policy grid

Compare the two policies scenario by scenario in the raw results. S3 costs 30 runner-minutes under blind retry and 22 under classified retry; S4 costs 34 and 22. Those 8 and 12 minutes make up the 20. In S3 the extra attempt made the decision worse: `test-c` found the defect, the retry passed, and the change was delivered. In S4 both retries failed again and the change was rejected either way. Neither retry improved a decision.

Under review, S2 ends held at 16 virtual minutes and 28 runner-minutes, where classified retry delivered it at 18 and 30. The clean change waits for a person whose time the model does not count. A classifier that sees only failure types cannot separate them: S2 and S7 report the same sequence, a transient failure and then success, and only the stipulated truth differs. In this fixture the failing job differs (`test-b` against `test-c`), so a rule keyed on job identity would separate these two scripts. Nothing in a real pipeline guarantees that a misreported defect surfaces in a different job from a genuine transient, so such a rule would fit the fixture rather than the problem. Under any rule that sees only failure types, holding S7 means holding S2.

The serial route reached the same outcome and effects as the parallel route in all 35 pairs, with the same runner-minutes, and finished 12 virtual minutes later in every pair. It saves no runner-minutes here. The fixture has one pipeline, no other tenants and no setup cost per job, so it cannot show whether serialization would change contention on a shared pool. The counts are scripted constructed outcomes, not failure rates.

[Return to Chapter 5](../chapters/05-pipeline-complexity.md)
