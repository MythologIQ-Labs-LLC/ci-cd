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

An independent AI review (internal evidence retained) identified this confound. Changing only the detector to recognize odd-numbered IDs produces a reversal, which the author subsequently reproduced from the original source:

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

### A constructed comparison at matched obligations

The historical campaigns above are retained exactly as they were reported. A newer constructed experiment, separate from both campaigns and from [Laboratory 2](../practice/labs/cadence.md), asks a narrower question. If every treatment must meet the same admission obligations, how do serial, batched and speculative qualification, and two ways of handling a superseded revision, compare on work, makespan and decision latency? Its model, its eight hand-derived oracle cells and its predictions were registered on [issue #10](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/10) before any code was written. The result receipt is on the same issue.

Eight changes enter an ordered admission queue. Time is virtual and counted in whole minutes. Testing a subject that adds k candidate changes takes s + 2k, which is the S(b) of section 3 with no interaction term. A run fails if any change in its subject, the prefix or the tested set, is faulty. A result can support admission only if its prefix equals the admitted base when the decision is made and every change in it is still the current revision. Unlike the arithmetic of section 3, a faulty change is ejected and held: nothing is repaired and nothing is retried.

| Treatment | Rule |
|---|---|
| Serial | One run at a time: the head of the queue on the current base. |
| Batch of 2, 4 or 8 | One run at a time on the first b waiting changes, started when b are waiting or no further arrival or revision is scheduled. A failed batch is isolated by testing each member alone on the current base, in order. |
| Speculative | Up to c concurrent single-change runs, each on the predicted prefix of every undecided change ahead of it. A run that assumed an ejected change is cancelled or discarded; its work is still charged. |
| Cancel (W5 only) | A superseded revision is removed when its replacement arrives, and runs that include it are cancelled. |
| Keep (W5 only) | The scheduler notices supersession only at decision time and discards the stale result. |

Serial and batch treatments use one slot whatever the capacity; only speculation uses extra slots. The roster has five workloads. W1 has eight clean changes thirty minutes apart. W2 has eight clean changes at minute zero. W3 is W2 with change 2 faulty, and W4 is W2 with changes 2, 4, 6 and 8 faulty. In W5 changes arrive ten minutes apart and change 2 is replaced at minute 15 by a clean revision. Each workload runs with setup 0, 10 and 60 and with capacity 1 and 3, giving 30 cells and 180 treatment rows; each W5 cell has ten rows, five treatments under each policy.

Each row records offered, delivered, held and superseded revisions, aggregate work including discarded and cancelled work, makespan from first arrival to last decision, and mean decision latency and queue wait over delivered and held revisions. The obligations are recomputed from the final state, independently of the scheduler's bookkeeping. No faulty or superseded revision may be admitted, every clean current revision must be admitted, none may be left undecided, and every admission must rest on a used run whose prefix matched the base. Within a cell, a treatment that meets every obligation is *favored* when no other treatment is at least as good on work, makespan and mean latency and better on one of them. Otherwise it is *disfavored*. Identical vectors are reported as ties. No treatment is required to win.

All eight hand-derived cells match exactly. There are no obligation violations in any of the 180 rows, and offered equals delivered plus held plus superseded in every row. With setup ten, the clean burst reproduces section 3's 96, 56, 36 and 26 units for serial qualification and batches of two, four and eight. With one slot, speculation equals serial in every cell, as predicted.

![Constructed cadence treatments: for each of 30 cells, every treatment's work, makespan and mean decision latency, shaded favored or disfavored](../../figures/02-cadence-treatments.svg)

*Constructed fixture in virtual minutes and execution units, generated from the retained raw output. It is not a measured merge queue, runner time or billing.*

| Workload | Setup | Favored, capacity 1 | Favored, capacity 3 |
|---|---:|---|---|
| W1 sparse clean | 0 | serial, speculative | serial, speculative |
| W1 sparse clean | 10 | all five | all five |
| W1 sparse clean | 60 | batch2, batch4, batch8 | batch2, batch4, batch8, speculative |
| W2 bursty clean | 0 | serial, speculative | speculative |
| W2 bursty clean | 10 | batch8 | batch8, speculative |
| W2 bursty clean | 60 | batch8 | batch8 |
| W3 one fault in a burst | 0 | serial, speculative | serial, speculative |
| W3 one fault in a burst | 10 | serial, batch2, speculative | serial, batch2, speculative |
| W3 one fault in a burst | 60 | batch2 | batch2, speculative |
| W4 dispersed faults | 0 | serial, speculative | serial, speculative |
| W4 dispersed faults | 10 | serial, speculative | serial, speculative |
| W4 dispersed faults | 60 | serial, speculative | serial, speculative |
| W5 supersession | 0 | serial and speculative under both policies; batch4/cancel | the same |
| W5 supersession | 10 | batch2, batch4, batch8, all with cancel | batch2, batch4, batch8 and speculative, all with cancel |
| W5 supersession | 60 | batch4, batch8, both with cancel | batch4, batch8 and speculative, all with cancel |

The bursty workloads at setup ten and capacity three show the shape of the tradeoffs. Each entry is work / makespan / mean decision latency.

| Treatment | W2 clean | W3 one fault | W4 dispersed faults |
|---|---:|---:|---:|
| Serial | 96 / 96 / 54 | 96 / 96 / 54 | 96 / 96 / 54 |
| Batch of 2 | 56 / 56 / 35 | 80 / 80 / 57.5 | 152 / 152 / 89 |
| Batch of 4 | 36 / 36 / 27 | 84 / 84 / 66 | 132 / 132 / 81 |
| Batch of 8 | 26 / 26 / 26 | 122 / 122 / 80 | 122 / 122 / 80 |
| Speculative | 96 / 36 / 22.5 | 108 / 36 / 25.5 | 132 / 48 / 30 |

Four results matter for the chapter.

**Dispersed faults defeat batching.** In W4, serial and speculative qualification are the only favored treatments in all six cells, and every batch size is disfavored. Each failed batch pays for its own run and then for isolating every member. This agrees with section 3 at setup ten. At setup sixty it does not: section 3 moves the dispersed-fault minimum to a batch of eight, while here individual qualification stays cheapest, 496 units against 572 for a batch of eight. The difference is the retry rule. Section 3 charges a retry after repair, which means four individual retries but only one retry of a batch of eight, and every retry carries the setup cost. At setup ten every W3 and W4 work total here is exactly the matching section 3 value (one failing change, or four dispersed failures) less those retry runs: for example 108 − 12 = 96 for individual qualification with one fault, and 148 − 26 = 122 for a batch of eight. Neither model tells you which retry rule describes your queue.

**Clean bursts reward large batches only when setup is expensive.** In W2 with setup ten or sixty, a batch of eight is favored in every cell. With zero setup every treatment costs 16 units, so batching saves no work and only adds latency. One fault in the same burst changes the answer. In W3, batches of four and eight are disfavored in every cell, and a batch of two is favored at setup ten and sixty. With sparse clean arrivals (W1), batches gain nothing at zero setup, every treatment is favored at setup ten because work and latency pull in opposite directions, and serial qualification is disfavored at setup sixty.

**Speculation buys time with work.** With three slots, speculation never used less work than serial qualification under the same policy. At that capacity it used more in every W3 and W4 cell, because runs built on a prefix that contained an ejected change were thrown away: 12 of its 108 units in W3 at setup ten, and 186 of its 682 units in W4 at setup sixty. It is still often favored, because nothing else matches its makespan and latency. Whether that trade is worth making depends on what a slot costs, and the model does not price slots.

**Cancelling superseded work dominates keeping it once setup is non-zero.** At setup ten and sixty, for every treatment and both capacities, the cancel policy is at least as good as keep on all three measures and better on at least one, and keep is never favored. At setup ten with one slot, serial qualification costs 108 units under keep, 12 of them discarded, against 99 under cancel, 3 of them cancelled. At setup zero the policies tie for serial, batch-of-two and speculative qualification, because those treatments decide change 2 before its revision arrives at minute 15.

That last case is also the experiment's main semantic caveat. The registration did not say what a revision of an already-decided change means. The scheduler treats it as an ordinary follow-up change, so in the two W5 cells at setup zero those three treatments deliver nine revisions while batches of four and eight deliver eight and supersede one. The comparison vector does not include the delivered count, so these rows are compared on unequal delivered work; the figure marks the rows that deliver fewer revisions with an asterisk. The receipt on issue #10 records this deviation and a second one, a planted defect that had to be redefined before the tests could detect it.

#### What it establishes and what it does not

The experiment shows that, in this constructed model, the favored treatment depends on fault placement, setup cost, arrival pattern, capacity and supersession policy, and that no treatment is favored in every cell. It reproduces section 3's clean batching arithmetic and shows how the ejection assumption changes the faulty-workload answers. Its obligation checks show that every treatment compared did so without admitting a faulty or stale revision and without dropping a held change from the denominator.

It does not measure a real merge queue, runner time, queue wait or billing. Virtual minutes and execution units are stipulated, and so is the cost of two units per change. Faulty changes are ejected rather than repaired. Interaction faults, flaky failures and detector misses are not modelled; the final check always detects a faulty change. Five workloads of eight changes do not represent any real arrival or failure distribution, and the comparison uses only three measures. One author built the model, the oracle cells and the predictions. The independent elements are the hand-derived cells, the final-state obligation check, and four planted scheduler defects that the tests require to fail: admitting a failed batch, keeping a result after its prefix changed, admitting a superseded revision, and dropping a held change. It is a third constructed model in this chapter. It shares section 3's cost function but not its retry rule, and it shares no population with the two event campaigns or with Laboratory 2. Do not pool its 180 rows with their outcomes.

#### Reproduce and adapt

From the repository root, with CPython 3.10 or later and the standard library:

```sh
python proofs/cadence_treatments.py > cadence-treatments.json
python -m unittest discover -s proofs -p test_cadence_treatments.py
python -O -m unittest discover -s proofs -p test_cadence_treatments.py
python manuscript/figures/build_experiment_figures.py --check
```

The tests compare the command's output with the retained file in normal and optimized mode, check the eight registered cells and the chapter's clean arithmetic, and run the planted defects. For this edition the output was byte-identical to the retained file in both modes with CPython 3.13 on Linux x86-64, and all ten tests passed in both modes. The [experiment](../../../proofs/cadence_treatments.py), its [tests](../../../proofs/test_cadence_treatments.py), the [raw results](../../../proofs/results/cadence-treatments.json), the [figure module](../../figures/fig_02_cadence_treatments.py) and an [inactive workflow template](../../../workflows/29-cadence-treatments.yml) are included. The [local reproduction procedure](../../../docs/reproduction.md) runs the same checks with the rest of the collection.

Template 29 starts only on manual dispatch, has `contents: read` permission, pins its checkout action and runs nothing but the constructed fixture and its tests. The [catalog qualification receipt](../../../docs/catalog-qualification.md) records one hosted run of a copy of the template, with a `pull_request` trigger added, on a standard GitHub-hosted runner. It succeeded. That run shows that the fixture and tests run on a hosted runner; it says nothing about how any provider's merge queue behaves. Before you put a real merge queue behind the ideas in this section, check the following for your own provider and repository:

- how the provider forms groups, how large they can be and how long it waits to fill one;
- that `merge_group` events actually trigger the qualification you require (the shape template [06-merge-queue.yml](../../../workflows/06-merge-queue.yml) shows the trigger), and that the required check names reported for a merge group match the ones branch protection requires;
- what happens to a failed group: whether the provider bisects, retries or ejects, and whether an ejected change can be re-queued without losing its history;
- how superseded and stale runs are cancelled, and whether a result built on a stale prefix can still satisfy a required check;
- measured setup and per-change run costs, your actual failure clustering, and what an extra slot costs, in place of the stipulated values here;
- permissions: keep the workflow read-only unless an effect genuinely needs more, and replace the fixture step with your real checks rather than deleting the obligations they enforce.

## 7. Accounting for the work that did not succeed

Returning to the Case B case, the investigation recovered timestamped log spans from two successful scoped gates and selected cancelled jobs. This allows us to distinguish several time quantities that a dashboard may otherwise conflate.

For each observed job, define its observed log interval I between the first and last timestamped log records. Let A be the sum of interval lengths, U the length of their union, E the log-interval envelope from the earliest start to the latest end, O overlap excess and G uncovered envelope time. The same interval arithmetic applies to provider job start/completion timestamps, but log spans and job intervals are different observed quantities. The measurement vocabulary (internal evidence retained) specifies both and distinguishes the provider run-record span.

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

Other historical cases expose different boundaries. Case A [case record] remained open at the recorded snapshot despite some successful qualification runs; the bootstrap and certified paths had failures. A targeted diagnostic run emitted a timeout, while a repair run recorded a register refusal. Timeout and semantic refusal are different dispositions. Neither demonstrates delivery.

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

**Exercise 9. Read a matched-obligation comparison.** In the constructed cadence-treatment experiment, take workload W3 (eight changes at minute zero, change 2 faulty) with setup ten and three slots. Derive by hand the work and makespan of 84 for batches of four. Speculative qualification records 108 units of work, 12 of them discarded: which run produced the discarded work, and why is speculation still favored? Serial qualification is not best on any single measure in this cell; why is it still favored? What would you measure before carrying either conclusion over to a real merge queue?

[Worked solutions and feedback](../practice/02-cadence-solutions.md)

## Engineering takeaway

Qualification should be scheduled to obtain applicable evidence before the decision that needs it. Setup amortization, early diagnosis, grouping and speculation can improve delivery under particular conditions. Their value depends on failure clustering, resource capacity, feedback delay, the validity of evidence and the obligations that must be preserved. Measure unsuccessful work as carefully as successful work, and do not treat an economic comparison as permission to weaken assurance.

The next chapter asks how to establish that evidence remains relevant after the system changes. Cadence and reuse are only as sound as our understanding of that change.

[Chapter 3: Change propagation and evidence invalidation](03-change-propagation.md) · Full research · [Chapter 1](01-assurance-opening.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 02 v0.8 · Claim qualification · Bibliography · Historical event receipts · Pinned obligation audit · Within-campaign comparison · Output audit

- The constructed cadence-treatment experiment, its pre-registration and result receipt ([issue #10](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/10)), and the [local reproduction procedure](../../../docs/reproduction.md). It adds a comparison of serial, batched, speculative and supersession treatments held to the same admission obligations; it does not extend the historical campaigns or their populations.

The underlying research retains an incomplete matched native equivalent-assurance comparison, attempt-complete allocations/billing, full source-method appraisal, independent review and operational outcomes. The reader-facing examples and exercises do not close those gaps. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 2](../practice/harbor-dispatch-case.md#2-cadence-change-the-timing-before-removing-evidence) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#2-cadence). [Laboratory 2](../practice/labs/cadence.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
