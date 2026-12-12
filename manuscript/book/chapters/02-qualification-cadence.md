# Chapter 2: Qualification Cadence
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** distinguish qualification from diagnostic feedback; calculate the competing effects of setup amortization and batch delay; recognize when early verification, speculation or reuse can become stale; account for failed and cancelled attempts; and justify a qualification schedule without weakening applicable obligations.

Chapter 1 established why verification activities should be judged by the evidence they contribute. This chapter asks when that work should be performed. It develops the retained Chapter 02 research, preserving its models, historical comparisons and limitations.

## 1. The same change, a different qualification problem

In the historical Case B documentation campaign recorded in Case B record, an earlier full qualification attempt was cancelled. A later scoped documentation route succeeded and its result was reused during landing. The two candidates contained exactly the same README contribution, as verified in the within-campaign source audit.

At first sight, this appears to be an ideal comparison of expensive full qualification with a cheaper targeted route. It is not. The base moved, the effective workflows changed, and the later attempt had a qualified baseline unavailable to the earlier one. The original full fallback was required under its applicable evidence conditions. Its cancellation does not make it unnecessary in retrospect.

The investigation is valuable for a different reason: it shows that qualification is not just a function of the files an engineer modifies. It also depends on the integration subject, the applicable obligations, the evidence available at that point, and the authority under which that evidence can be reused.

The economic question is consequently not how to run fewer checks at any cost. It is how to obtain the necessary evidence at the right time, with the least avoidable work and delay, while retaining the conditions of legitimate admission.

## 2. Different work at different times

A verification activity can serve different purposes depending on where it occurs in the delivery process.

| Activity | Purpose | Necessary boundary |
|---|---|---|
| Early diagnostic | Find a defect while correction is relatively close to implementation. | Does not automatically qualify the final integration subject. |
| Scoped qualification | Establish applicable properties of a defined change or component. | Requires a justified scope and dependency inventory. |
| Full qualification | Establish all applicable obligations for the intended transition. | Full configured execution is insufficient if mandatory detectors are absent or ineffective. |
| Requalification | Establish a proposition again after evidence becomes invalid or incomplete. | May be technically or procedurally necessary, rather than waste. |
| Evidence reuse | Retain a previous observation where its applicability survives the change. | Requires identity, context, freshness, oracle and authority evidence. |
| Speculative execution | Start work before the final subject or admission order is settled. | Results must remain applicable when consumed; stale work remains a cost. |

The same command may serve as an early diagnostic in one circumstance and required qualification in another. A local test, for example, might identify a defect before hosted verification begins. It may still be necessary to test the final integration artifact on a target environment. An earlier successful run does not answer whether the final candidate contains a newly introduced dependency or whether the target environment behaves equivalently.

Qualification cadence concerns the timing, grouping and reuse of evidence. It cannot silently redefine the obligations that make the next transition legitimate.

![Illustrative qualification cadence tradeoff from the original research](../../figures/02-cadence.svg)

*Hypothesis illustration, not a measured universal curve. The following experiments demonstrate why the relationship can take several shapes.*

## 3. The arithmetic of batching

Suppose qualification has a fixed setup cost, such as preparing an environment or initializing a test harness. Combining several changes may permit the setup to be shared.

Let the cost of a batch of size b be:

$$
S(b)=s+m(b)+g(b)
$$

where s is fixed setup, m is the scalable execution cost, and g is the interaction or coordination overhead. All terms use the same declared cost unit. For a clean workload with no interaction overhead and linear scalable execution, sharing setup can reduce aggregate work.

That is only the initial run. If a batch fails, it may require isolation, repair and repeated qualification. An expected execution-cost model is:

$$
E[C_b]=S(b)+q_b E[D_b\mid \mathrm{failure}]
$$

Here q is the probability of batch failure under a defined workload, and D is additional execution for isolation and repair-related verification. Invalidation and requalification outside that definition must be accounted for separately. Avoid counting the same execution twice.

No assumption of independent candidate failures is necessary. A change in a shared dependency may affect multiple candidates. Faults can cluster, or a fault may exist only when two individually valid changes are combined.

### A worked boundary experiment

The original Chapter 02 arithmetic enumeration used eight changes arriving five minutes apart. Each change contributes two execution units and each qualification run has a fixed setup of zero, ten or sixty units. Batch sizes are one, two, four and eight.

A failed batch pays for the initial run, individual isolation runs for each member when the batch has multiple members, and a successful full retry. Singleton failures retry directly. Repair is perfect and has no separate cost in this model. These assumptions are deliberately simple; the results are execution units, not runner-minutes, bills or observed repository performance.

Consider setup cost ten:

| Fault pattern | Individual | Batches of 2 | Batches of 4 | Batch of 8 |
|---|---:|---:|---:|---:|
| Clean | 96 | 56 | 36 | 26 |
| One failing change | 108 | 94 | 102 | 148 |
| Four clustered failures | 144 | 132 | 102 | 148 |
| Four dispersed failures | 144 | 208 | 168 | 148 |

For the clean batch of eight, the cost is one setup of ten plus sixteen scalable units, giving 26. For eight separate clean runs, it is eight times twelve, giving 96.

Now put a fault in just one member of a two-change batch. Its initial run costs fourteen. Two isolation runs cost twenty-four, and the repaired full batch costs fourteen again. That group costs fifty-two; the other three clean pairs cost forty-two in total. The campaign therefore costs ninety-four units.

The interesting contrast is between clustered and dispersed failures. The number of faulty candidates is the same, but their distribution determines how many groups need isolation and repetition. The clustered pattern favors groups of four under these assumptions; the dispersed pattern favors individual qualification. Increasing setup to sixty changes the dispersed minimum to a batch of eight. With zero setup and clean inputs, all sizes cost sixteen.

There is no universal best batch size, and the experiment rejects the idea that cost must always have an interior minimum. A team needs evidence about its actual setup, change interaction, failure distribution and repair process. Counting failed changes alone is insufficient.

### The price of waiting for a batch

Even when execution becomes cheaper, batching can delay feedback.

For a fixed size b and equally spaced arrivals at rate lambda, the first item waits for b-1 arrival intervals, the second waits for b-2, and the last waits for none. The mean formation delay is:

$$
E[T_{\mathrm{formation}}]=\frac{b-1}{2\lambda}
$$

With five-minute arrival intervals, the mean formation delays for sizes one, two, four and eight are zero, 2.5, 7.5 and 17.5 minutes. These values are the waiting time to form a complete group, not total time to qualification or delivery.

In a real workflow, queueing, execution, isolation, review and repair can overlap. Calendar lead time should be calculated from the actual event graph or relevant intervals, rather than by indiscriminately summing every activity's duration.

## 4. What the literature contributes

Reported empirical and simulation studies support studying batch strategies, rather than assuming that every candidate needs an isolated full run or that deferring everything is automatically efficient.

The [ICSE 2022 journal-first report by Beheshtian and colleagues](https://conf.researchr.org/details/icse-2022/icse-2022-journal-first-papers/61/Software-Batch-Testing-to-Save-Build-Test-Resources-and-to-Reduce-Feedback-Time) reports approximately 44–50% fewer build-test executions across five studied strategies. That is a count of executions, not a percentage reduction in elapsed release time or actual billing. The [FSE 2023 parallel batch testing study](https://2023.esec-fse.org/details/fse-2023-research-papers/14/Accelerating-Continuous-Integration-with-Parallel-Batch-Testing) investigates how parallel batching can trade machine demand against feedback delay.

A [large-scale comparison of selection, prioritization and batching](https://mcislab.github.io/publications/2025/emse_scale.pdf) illustrates an essential distinction: reducing the time to a test verdict can come with missed failures if a selection method excludes relevant tests. Its simulation models historical test outcomes, not the complete lifecycle of a release. The studies share research lineage, so their findings should not be counted as independent replications merely because they appear in separate publications.

The [GitHub merge queue operational report](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day/) describes a deploy-before-merge monorepo transition with higher merged PR throughput and a reported 33% reduction in average shipping wait. It involved concurrent workflow and tooling changes and is not a controlled estimate of the benefit of one scheduling mechanism. The [Rust compiler CI guide](https://rustc-dev-guide.rust-lang.org/tests/ci.html) provides a different operational example: scoped pull-request checks alongside fuller current-base integration qualification.

The lesson from the literature is to distinguish selection, timing, grouping and admission. A strategy that reorders the same required evidence differs fundamentally from one that removes a detector. The retained bibliography and research appraisal identify the original sources; targeted source checks are not exhaustive methods review.

## 5. Why faster feedback and lower occupancy can disagree

A single arithmetic model cannot describe all the timing decisions in a delivery system. The first executable event model in the research extends the comparison to finite runner capacity, candidate arrivals, review, repair, early diagnostic work and stale speculative receipts.

The event harness evaluated seven strategies across 160 constructed input cells, for 1,120 outcomes. Eight implementation-ready candidates reach simulated admission in order. Full qualification is assumed to have a complete oracle; repairs succeed; review is serialized and accounted per group. This is sensitivity analysis, not calibrated production forecasting.

One selected workload uses setup twenty, one-unit arrival intervals, three runners, review ten and repair delay twelve. These values are model units.

| Strategy | Clean: occupancy / elapsed | Dispersed failures: occupancy / elapsed |
|---|---:|---:|
| Full per change | 176 / 256 | 308 / 436 |
| Current-base speculation per change | 330 / 268 | 462 / 436 |
| Fixed groups of two | 96 / 137 | 240 / 329 |
| Fixed groups of four | 56 / 79 | 140 / 187 |
| Speculative groups of four | 84 / 79 | 168 / 187 |
| Early scoped diagnostics, groups of four | 80 / 82 | 80 / 93 |
| Deferred group of eight | 36 / 53 | 90 / 119 |

The cheapest clean route in this example is also the fastest. But the favorable dispersed-fault result for scoped diagnostics is not a reliable ranking. The original harness places all four dispersed faults at even-numbered candidate IDs and detects only even-ID faults during scoped diagnosis. Its apparent advantage is therefore conditioned on perfect alignment of the detector with that particular pattern.

### A detector's opportunity matters as much as its sensitivity

An [independent AI review](../editorial/independent-manuscript-review-7809ff9c.md) identified this confound. Changing only the detector to recognize odd-numbered IDs produces a reversal, which the author subsequently reproduced from the original source:

| Four dispersed faults, same execution conditions | Occupancy | Elapsed |
|---|---:|---:|
| Fixed groups of four, no scoped checks | 140 | 187 |
| Scoped diagnostics detect all four faults | 80 | 93 |
| Scoped diagnostics detect none of the four faults | 164 | 190 |

The all-detected and none-detected rows concern exactly the same fault placement. Only the early detector's opportunity changes. The same idealized final gate catches the remaining faults in both cases. The original table is retained as a historical model output, not as support for choosing scoped qualification. The broad ranking claim is withdrawn.

Consider two groups of four candidates. Each full group costs 20 + 2 × 4 = 28 units. An initially failing group adds a 14-unit isolation job and a 28-unit full retry, for 42 extra units. Eight scoped diagnostics add 8 × 3 = 24 units. Let G denote how many initially affected groups become completely fault-free before their first full execution because of early diagnosis. For the fixed, non-speculative route:

$$
\Delta W=24-42G.
$$

If no group's failure cycle is prevented, scoped work costs 24 extra units. If one cycle is prevented, it saves 18; if two are prevented, it saves 60. This is a work identity for this particular model, not a general cost law.

Suppose four faults lie in a single group, and the early detector catches three. The remaining fault still triggers that group's isolation and retry. If the same four faults are split across two groups and three are detected, at least one entire group's later failure is prevented. Identical realized sensitivity (75%) can therefore produce opposite occupancy results.

The successor experiment enumerates all 70 four-of-eight fault placements and all 16 possible detected subsets of those four faults. It separates fixed and current-base speculative routes, one or three runners, zero or twelve repair-delay units, and review costing ten units per group or ten per member. The 17,920 matched comparisons use a predeclared design. The original source, outcomes and the initially failed reproduction assertion are preserved.

For the selected fixed route with three runners, per-group review and repair delay twelve, the bounds below compare scoped against fixed qualification. A negative delta means less work or shorter elapsed time. They describe extrema across fault placements and detected subsets, not expected values.

| Realized early detection | Occupied-work delta | Elapsed-time delta |
|---|---:|---:|
| 0 of 4 | +24 | +3 |
| 1 of 4 | −18 to +24 | −51 to +15 |
| 2 of 4 | −18 to +24 | −51 to +15 |
| 3 of 4 | −18 to +24 | −51 to +15 |
| 4 of 4 | −60 to −18 | −96 to −39 |

In all eight tested fixed-route conditions, detecting all four faults is the first sampled level at which every placement and subset is no worse on both measures. At partial sensitivity, placement can change the decision. This is a finite boundary, not a measured minimum acceptable sensitivity for real systems.

An instructive exception occurs with one runner, zero repair delay and per-group review in the speculative comparison. Even diagnostics that detect nothing can delay premature full execution and prevent a stale receipt: 24 units of diagnostic work replace 28 units of stale work. That produces four units less occupancy and seven units less elapsed time for every zero-detection placement in that stratum. A simpler scheduling correction might obtain the same advantage without the diagnostics. Do not attribute this effect to improved detection.

The summary and raw comparison records retain all strata and assumptions. The experiment still presumes complete final detection, successful repair and no early false positives; it cannot establish real-world economic superiority. In practice, measure which complete qualification cycles the diagnostic prevents, what it costs, and whether scheduling changes alone could achieve the same improvement.

Notice what is not measured: actual billing, human repair capacity, deployment or a real provider merge queue. The model begins after implementation readiness and assumes a particular complete full oracle. The results therefore cannot establish acceleration of development or operational delivery in an actual organization.

A comparison should preserve more than two measurements where they matter. Useful diagnostic feedback may arrive much earlier than final admission. A deferred route might finish the complete campaign quickly yet delay feedback for its first item. Censored and cancelled work must remain visible. The complete stored outcomes retain these separate measures.

## 6. Speculation, adaptation and the validity of evidence

Speculation attempts to overlap expensive verification with work that has not yet reached the front of an admission queue. Its value depends on whether the verified subject will still be relevant when the decision is made.

Consider three candidates A, B and C in an ordered queue. If C is tested against the present base while A and B remain pending, its evidence may omit changes that will be present at C's eventual admission. A predictive route can instead test a prefix containing the expected earlier changes. That may avoid repeated work if those earlier changes remain exactly as predicted.

But a repair to A, a new external base or a changed admission order may invalidate the predicted subject. The resulting work was genuinely executed; the receipt may no longer support the intended decision. Speculation is therefore a latency and resource tradeoff, not a way to ignore identity.

The second constructed event harness modeled twelve candidates and nine strategies over 384 paired cells. It varied arrivals, capacity, setup, an external base change and the ability of a modeled final detector to expose planted defects. Unlike the first model, it included cross-group coupled faults, persistent detector misses and an abstract ordered-prefix identity checked before and after review.

Across 3,456 executions, the research used a separate evaluation oracle to identify admitted planted defects. That evaluation oracle knows the constructed truth; it is not available to a real admission policy. The deliberately imperfect final detector is a planted threshold, not a measured real-world recall rate.

| Compared strategies | Cells where both met the planted-fault filter | First dominates second | Second dominates first |
|---|---:|---:|---:|
| Predictive individual vs current-base individual | 192 | 125 | 0 |
| Adaptive vs fixed groups of four | 192 | 36 | 110 |
| Predictive-adaptive vs adaptive with scoped checks | 256 | 4 | 101 |
| Deferred twelve vs scoped groups of four | 192 | 106 | 16 |

Here dominance means no worse on aggregate occupancy and makespan, and better on at least one. Other cells include ties and tradeoffs. The comparison is conditional on both alternatives escaping no planted fault and leaving no planted fault behind. It does not establish equivalent real-world detector coverage.

One hundred twenty-eight of the 384 input cells had no eligible strategy under that experimental filter. All 1,728 runs using the perfect final threshold had zero planted escapes. Under the imperfect threshold, scoped variants sometimes supplied useful additional detection, but did not universally prevent unsafe modeled admissions.

The result illustrates two principles. First, economic ranking is meaningless if a candidate fails a mandatory technical obligation. Second, increasing the sophistication of a scheduling policy does not guarantee improvement. The tested adaptive heuristic frequently lost to fixed grouping. That does not refute all adaptive scheduling; it does make an untested claim of adaptive superiority unjustified.

A predictive strategy may beat an inefficient speculative baseline and still lose to a simpler fixed or serial strategy. Include both comparisons. Inspect stale occupancy, not only successful runs. If a detector persistently misses a defect, retrying it unchanged does not independently create the missing detection.

The paired outcomes, research claim register and original manuscript retain the full controls, assumptions and negative results. The two event campaigns are distinct constructed models. Their 4,576 outcomes are treatment evaluations, not independent production incidents.

## 7. Accounting for the work that did not succeed

Returning to the Case B case, the investigation recovered timestamped log spans from two successful scoped gates and selected cancelled jobs. This allows us to distinguish several time quantities that a dashboard may otherwise conflate.

For each observed job, define its observed log interval I between the first and last timestamped log records. Let A be the sum of interval lengths, U the length of their union, E the log-interval envelope from the earliest start to the latest end, O overlap excess and G uncovered envelope time. The same interval arithmetic applies to provider job start/completion timestamps, but log spans and job intervals are different observed quantities. The [measurement vocabulary](../editorial/measurement-reconciliation-v0.17.md) specifies both and distinguishes the provider run-record span.

$$
A=U+O,\qquad E=U+G
$$

Overlap excess is multiplicity-weighted: three simultaneous jobs contribute more overlap excess than two. Uncovered envelope time describes a gap in the selected log coverage. It is not, on its own, a measured scheduler queue, dependency delay or idle runner allocation.

| Selected observed gate | Aggregate log span (s) | Covered union (s) | Envelope (s) | Uncovered (s) |
|---|---:|---:|---:|---:|
| Case B campaign 1, scoped CI | 641.501 | 384.674 | 396.659 | 11.985 |
| Case B campaign 2, scoped CI | 1021.777 | 693.319 | 1034.606 | 341.287 |

The later gate had a 335.171-second interval between the plan's final log timestamp and the documentation job's first timestamp. That is a useful investigation lead, not a proven opportunity to reduce scheduler waiting. The cases differ in workload, scope and implementation. The logs do not provide authoritative runner allocation or complete billing. See the retained timing receipts and interval reconstruction.

The earlier cancelled full run for [case record], Case B record, also consumed work. Three selected cancelled job logs span 2,622.613 seconds in aggregate. The historical issue separately reports 573 job-minutes for the cancelled full attempt and 835 seconds for successful scoped PR and landing CI/repro. Those reported quantities total 586 minutes and 55 seconds of selected consumption, approximately 97.6% associated with the cancelled attempt.

The partial log spans are not additional consumption to add to the reported total. Nor does the cancellation share establish an avoidable-work fraction. A qualified baseline was missing initially; a full fallback was legitimate. The cost of a successful earlier full counterfactual is unknown.

Other historical cases expose different boundaries. Case A [case record] remained open at the recorded December 8 snapshot despite some successful qualification runs; the bootstrap and certified paths had failures. A targeted diagnostic run emitted a timeout, while a repair run recorded a register refusal. Timeout and semantic refusal are different dispositions. Neither demonstrates delivery.

The Case F [case record] historical snapshot shows a 244-second PR age and two successful returned runs. That is not complete development-to-admission lead time; implementation before PR creation is absent. Case B [case record] and Case B record concern other qualification scopes, including the README and provisional banner change in [case record]. They cannot serve as matched full versus scoped controls. The anonymous report in Case G [case record] and proposal Case G record remain reported workload observations and conditional design leads; no consumer identity is inferred.

The public retry-history study in [Chapter 8](08-lifecycle-portfolio-economics.md) provides a complementary counterexample: six Case O histories on one source revision had two advertised attempts each, but every earlier roster was empty. There was no observed repeated job name. Count attempts as coordination events and observed jobs as execution records; neither is an invoice or a complete account of work. An absent roster does not prove that no resources were consumed.

The engineering practice is to retain the offered work population and its entire known lifecycle. A successful final attempt does not erase a failed or cancelled attempt. An abandoned candidate is not a successful delivery. An unknown allocation time is not zero. Avoid a throughput denominator that counts retries or excludes every costly failure.

## 8. When previous evidence can legitimately be reused

The Case B investigation recovered two actual source-defined documentation qualification chains. These were not blanket rules that documentation changes are always harmless.

The older classifier allowed defined in-place regular-file changes, including README and Markdown under docs, plus explicit logo paths. The newer classifier used the trusted baseline inventory and regular-file, exact guide-row and case-collision constraints. Its main-branch routes remained restricted to full qualification in the inspected source. The observed scoped cases involved release-line routes.

The qualified baseline and its evidence were part of the decision. The landing route referred to the applicable scoped result rather than treating skipped jobs as freshly passed tests. A separate scoped packaging/reproducibility obligation remained.

The pinned obligation audit reconstructs the exact run references:

| Case | Predecessor | Baseline completion | Scoped CI | Landing reuse |
|---|---|---|---|---|
| Case B campaign 1 | Record 1A | Record 1B | Record 1C | Record 1D |
| Case B campaign 2 | Record 2A | Record 2B | Record 2C | Record 2D |

The [case record] reference was corrected during research; a different earlier chain had been mistakenly attributed to it. That earlier chain differs from the actual baseline by 22 commits and 40 changed files. The corrected chain matters because evidence from a different source may not establish the intended proposition.

Provider comparisons returned zero changed files for the relevant predecessor-to-baseline pairs. Exact whole-tree hashes were not independently computed through that connector. Artifact metadata and digest records were retrieved, but archive bytes and all predecessor job contents were not independently verified. The observed source-defined composition and route markers are stronger than a generic green status, yet they do not prove full transitive obligation equivalence.

### Isolating the mechanism

A controlled historical route replay used exact historical classifier and tree-composition excerpts, real disposable Git objects and mocked provider receipt predicates. Thirteen predeclared controls passed twice with identical outputs.

For an identical README contribution and base, absence of applicable baseline evidence selected full qualification; presence of the appropriate evidence selected the docs route. Wrong baseline, substituting CI evidence for repro, mixed source, executable mode, added Markdown or identical trees selected full. Matching equal-tree Linux and Intel composition allowed the scoped route, while missing components or mismatched second-parent trees refused reuse.

The experiment isolates an important mechanism: the correct qualification route can change when the available evidence changes, even with the same candidate. It does not execute the newer inventory-based route, prove real provider receipt authenticity or establish an economic saving. Raw replay results.

Chapter 3 develops the underlying problem of semantic dependency closure and evidence invalidation more fully. For now, the practical rule is that the proposition supported by a previous receipt must survive the current change. Repeating a command with a familiar name is not proof that it covers the same subject, and omitting a run is justified only when all relevant technical and binding procedural conditions are satisfied.

## 9. Apply the method: choose a qualification cadence

Begin with a bounded engineering decision, such as whether to run a particular integration gate per candidate or for a small group of candidates. Identify the existing route and the specific transition it supports. Use read-only evidence and disposable experiments; do not alter a required check, launch paid CI or change an admission rule simply to try a recipe.

First establish the eligible alternatives. Does each preserve the necessary detector and oracle, execute against the right subject and environment, and supply the evidence required by the legitimate admission authority? Where a scoped diagnostic is not sufficient for final qualification, preserve the latter. A proposed reuse route must prove applicability and fall back safely when it cannot.

Next characterize the workload. Recover offered scope and attempt identities, arrival and readiness events, dependency and coupling information, actual failure patterns, setup and execution measurements, and review/repair capacity. Preserve unknown and abandoned outcomes.

Compare a small set of meaningful alternatives, including the incumbent, a simple fixed schedule and no change. Test clean and adverse cases, stale receipts, an integration-only fault, failed isolation or cancelled work, and valid outcomes. Use exact subject and obligation comparisons rather than different repositories or different feature scopes as though they were a controlled experiment.

| Measure | What the comparison should retain |
|---|---|
| First useful feedback | Time to an applicable diagnostic, not merely first completed job. |
| Qualification lead time | Eligible candidate to legitimate admission; record missing endpoints. |
| Execution resources | Attempt-complete assigned intervals where available, with stale and cancelled work included. |
| Calendar timing | Actual dependencies, overlap, batch formation and waiting. |
| Lifecycle burden | Active review, agent and human repair, maintenance, billing and consequence costs. |
| Assurance and outcome | Mandatory obligations, false acceptance, false refusal, target and authority evidence. |

The preferred strategy is not necessarily the one with lowest occupancy or shortest makespan. It should be chosen within the feasible set and with a reasoned treatment of remaining tradeoffs. If the candidate route lacks applicable mandatory evidence, do not recommend substitution. If no matched cost or outcome evidence exists, report that gap and identify what would change the decision. No change or a justified hold may be the best current disposition.

## 10. Test your reasoning

**Exercise 1. Calculate batch cost.** Under the arithmetic model with eight changes, setup ten and two units per member, calculate the cost of a clean batch of four, a failed batch of four with one full isolation run per member, and a campaign with one failing group and one clean group.

**Exercise 2. Explain a ranking reversal.** The clustered and dispersed patterns both contain four failures. Why do their preferred batch sizes differ? What additional information would you need before choosing a size in a real repository?

**Exercise 3. Bound feedback delay.** Four changes arrive at five-minute intervals. Calculate their formation waits and mean. Explain why this is not their mean time to admission.

**Exercise 4. Challenge a speculative receipt.** A predictive run qualifies A+B+C. A is then repaired before admission. State whether the original receipt can automatically qualify C and what evidence would permit reuse or require requalification.

**Exercise 5. Account for a cancelled campaign.** The historical [case record] record reports 573 cancelled job-minutes and 835 seconds for the successful scoped route. Calculate the selected total and explain why it is not a causal savings estimate or an invoice.

**Exercise 6. Evaluate an adaptive policy.** In the paired constructed comparison, adaptive dominates fixed grouping in 36 cells and loses in 110 of 192 eligible pairs. Another 128 of the full 384-cell experiment have no eligible strategy. What conclusions can and cannot be drawn?

**Exercise 7. Interpret an uncovered interval.** A plan finishes logging and a later job begins logging 335.171 seconds later. What does this establish? Which additional evidence would distinguish provider waiting from dependency processing or missing log coverage?

**Exercise 8. Find the experimental flaw and repair the comparison (analysis).** Four of eight changes are defective. An early detector recognizes only even-numbered IDs. Explain why placing all defects on even IDs does not fairly represent its performance. Under the corrected fixed-group model, compare detecting three of four faults when all faults are in one group versus when they span both groups. If you have Node.js and the research tree, run the successor harness and inspect one matched contrast at each realized sensitivity. Predict the occupancy direction before reading the corresponding row, and identify an assumption that would prevent transferring the result to your own pipeline.

[Worked solutions and feedback](../practice/02-cadence-solutions.md)

## Engineering takeaway

Qualification should be scheduled to obtain applicable evidence before the decision that needs it. Setup amortization, early diagnosis, grouping and speculation can improve delivery under particular conditions. Their value depends on failure clustering, resource capacity, feedback delay, the validity of evidence and the obligations that must be preserved. Measure unsuccessful work as carefully as successful work, and do not treat an economic comparison as permission to weaken assurance.

The next chapter asks how to establish that evidence remains relevant after the system changes. Cadence and reuse are only as sound as our understanding of that change.

[Chapter 3: Change propagation and evidence invalidation](03-change-propagation.md) · Full research · [Chapter 1](01-assurance-opening.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 02 v0.8 · Claim qualification · Bibliography · Historical event receipts · Pinned obligation audit · Within-campaign comparison · Output audit

The underlying research retains an incomplete matched native equivalent-assurance comparison, attempt-complete allocations/billing, full source-method appraisal, independent review and operational outcomes. The reader-facing examples and exercises do not close those gaps. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 2](../practice/harbor-dispatch-case.md[case record]-cadence-change-the-timing-before-removing-evidence) before reading its [worked decision](../practice/harbor-dispatch-solutions.md[case record]-cadence). [Laboratory 2](../practice/labs/cadence.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
