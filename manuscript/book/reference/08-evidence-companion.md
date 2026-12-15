# Chapter 8 technical companion: evidence-reuse economics
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

This companion preserves the detailed evidence narrative relocated from [Chapter 8, Section 5](../chapters/08-lifecycle-portfolio-economics.md#5-evidence-reuse-must-earn-its-overhead). Experimental results, tables and limitations are retained; identifying source locators are held in restricted custody.

## Break-even sensitivity and subsequent evidence campaigns

The follow-up break-even experiment varies artificial SHA-256 work per detector, measuring 120 paired timings across two invocations. This is a different harness: five cases, three trials each per setting, 40 repetitions per timing, tuple-representation digests rather than the earlier eight-case compiled-predicate harness with JSON digests, 1,000 repetitions and explicit closure/authority controls. At zero extra rounds, its first full/reuse totals are 2.762/7.349 ms (ratio 2.661); the earlier first-run totals are 29.323/291.661 ms (ratio about 9.95). The ratios describe distinct implementations and workloads; they are not interchangeable estimates of one fixed overhead. No controlled decomposition of the overhead difference was performed.

| Extra hash rounds | Reuse timing change, first | Repeat |
|---|---:|---:|
| 0 | +166.08% | +180.18% |
| 8 | −13.01% | +8.10% |
| 64 | −23.13% | −26.37% |
| 256 | −23.31% | −31.10% |

At eight rounds, the aggregate ranking differs between invocations; only four of fifteen and five of fifteen individual pairs favor reuse. In the first invocation the slowest full-repeat timing (4.894 ms, local-change trial 2) is paired with 0.875 ms of reuse. Omitting that entire pair solely as a sensitivity calculation changes the aggregate reuse delta from −13.01% to +13.98%; the median paired reuse/full ratio is 1.159 (repeat: 1.202). The observation remains in the original total; its cause is unknown. This does not establish a stable crossover at eight rounds. At each of 64 and 256 rounds, fourteen of fifteen pairs in the first invocation and all fifteen in the repeat favor reuse. These counts describe the tested cases and timings, not a probability of benefit. The artificial workload is a sensitivity control and has no additional assurance value. These are actual local timings, not a calibrated crossover for CI or a reason to make tests more expensive.

These two experiments supply positive and negative observations for distinct constructed scenarios. They establish that fewer detector invocations need not reduce elapsed time, and that avoided detector work can exceed validation overhead in some measured conditions. They do not establish the prevalence, location or shape of crossover boundaries in real delivery workloads. Other combinations of detector cost, key construction, invalidation frequency, dependency topology, cache lifetime and execution environment remain research questions, not implied outcomes. See the prospective scenario-extension protocol.

### Expanded scenario experiment: interactions, not a single crossover

The prospectively frozen factorial experiment independently varies synthetic detector service work, validation work, change extent, dependency topology and cache lifetime. Twelve parity detectors, 216 factor combinations, two sequences and five repetitions yield 2,160 paired comparisons per invocation. Two executions on the same Linux environment agree on all non-timing arm observations and all 311,040 candidate detector-output comparisons against a separate same-author reference function. The deliberately incomplete key admits a planted fault; unknown closure re-executes and revoked authority holds in the separate controls. These controls are not included in cost ranking.

| Detector hash rounds | Validation rounds 0 | Validation rounds 16 | Validation rounds 128 |
|---:|---:|---:|---:|
| 0 | 2.280 | 6.392 | 35.031 |
| 32 | 0.837 | 1.277 | 4.426 |
| 256 | 0.693 | 0.748 | 1.175 |

Each entry is the median of 48 scenario-level median guarded/full elapsed-time ratios in the second invocation, not an aggregate cost ratio or probability. Baseline creation is included. Across both invocations 117 scenario medians favor reuse and 309 favor repetition consistently; six reverse direction. Even expensive detectors do not guarantee savings. With detector rounds 256, validation rounds 0, a valid sequential one-field-change sequence, local, cyclic and shared projections require respectively 3, 12 and 14 candidate detector calls versus 36 for repetition. Their repeat median ratios are 0.321, 0.561 and 0.569. The changed-field count is the same; the dependency closure is not.

Changing every field yields zero cache hits in this fixture. No such scenario median favors reuse in the first run; two are marginally below one in the repeat (0.998282 and 0.997386). These do not demonstrate a reduction in detector work or a durable timing advantage. Conversely, when detectors are cheap and validation expensive, even zero candidate executions cannot offset validation work (selected unchanged valid sequential case: ratios 43.466 and 41.206). The complete raw timings and four derived research figures are retained in the persistent evidence archive; see the execution receipt for identities, condensed observations and limitations.

The mechanism findings support conditional engineering decisions, not a universal cache policy. The fixture covers only three deterministic mutation starts, three transitions, synthetic CPU work and a same-author oracle. Its zero-field adverse case changes environment rather than input values. Native tests, persistent storage, authenticated producers, distributed transfer, concurrent loads and actual billing remain separate research questions.

### Actual compilation and native verification: Stage B1

The next prospectively frozen experiment replaces artificial detector service work with actual CPython compilation and actual C compile/link/run obligations. It uses four small, controlled source units in each family. Python syntax verification does not execute the Python code. C compilation and execution test the native exit condition. These are distinct verification contracts; only the full/guarded arms within a family are compared for assurance.

Two invocations yield 160 matched timing pairs, five repetitions per scenario per invocation, and 1,120 candidate detector-output comparisons, all matching the frozen same-author reference roster. In each invocation both families avoid 70 of 140 candidate detector executions, with the same 160 baseline calls per arm. Four separate deliberately incomplete-key controls per invocation accept planted faults and are excluded from economic comparisons. Unknown closure executes every candidate obligation; revoked authority holds without candidate execution.

| Candidate scenario | Full / guarded detector calls | CPython total median ratio, first / repeat | C compile/run total median ratio, first / repeat |
|---|---:|---:|---:|
| Unchanged | 4 / 0 | 0.902 / 1.049 | 0.450 / 0.500 |
| Nonconsumed documentation | 4 / 0 | 1.171 / 1.126 | 0.514 / 0.508 |
| Local valid change | 4 / 1 | 1.085 / 1.059 | 0.646 / 0.630 |
| Global/shared valid change | 4 / 4 | 1.533 / 1.671 | 1.039 / 0.987 |
| Local fault | 4 / 1 | 1.129 / 1.125 | 0.632 / 0.634 |
| Global/shared fault | 4 / 4 | 1.333 / 1.285 | 0.995 / 1.000 |
| Unknown closure | 4 / 4 | 1.355 / 1.400 | 0.982 / 0.994 |
| Revoked authority | 0 / 0 | 1.192 / 1.263 | 1.019 / 1.008 |

Ratios are medians of paired guarded/full elapsed times including baseline creation, not ratios of two independent medians. Fault and authority-hold rows are diagnostic outcomes, not successful delivery. For documentation-only changes, C reuse is about 49% faster in both invocations; CPython reuse is about 13–17% slower despite zero candidate compilation calls. For the one-module valid change, C reuse is about 35–37% faster; CPython reuse is about 6–9% slower. Baseline-inclusive cost is distinct from candidate-only time. All 16 cases' paired ranges, exact command exits and timings are retained. The C shared-valid ranking reverses around one; it demonstrates no repeatable advantage when every obligation reruns. These local measurements strengthen the conditional conclusion that validation cost, not avoided call counts alone, determines benefit.

This experiment uses actual engineering tools but constructed inputs on one Linux host. It does not establish typical Python/C project performance, full system toolchain closure, persistent or distributed reuse, or an independently governed receipt producer. See execution receipt, condensed data, and custody index for the complete raw archive and derived ratio figure.

### Persistent receipts and the measurement boundary: Stage B2

The persistent-receipt protocol extends the four-unit real-tool fixture with a local stored baseline receipt and a new consumer process for each candidate. Full repetition and guarded consumption are measured at both the worker-internal and process-inclusive boundaries. The receipt producer is measured separately. Across four 33-pair cohorts, all 960 detector-output comparisons match the frozen roster, including planted local/global faults and fallback for missing, corrupted or incompatible receipts. Twelve revoked-authority pairs execute no candidate obligations. Each cohort records 120 full candidate detector calls versus 78 guarded, with 42 hits. Reuse is not a claim of authenticated remote provenance.

| Family/invocation | Process-inclusive median ratio | Worker-internal median ratio | Baseline producer / receipt write (ms) |
|---|---:|---:|---:|
| CPython first | 1.052 | 2.084 | 0.372 / 0.101 |
| CPython repeat | 1.003 | 1.786 | 0.375 / 0.140 |
| Native C first | 0.903 | 0.245 | 106.210 / 0.280 |
| Native C repeat | 0.926 | 0.259 | 119.294 / 0.151 |

Each timing ratio is the median of fifteen paired successful-outcome comparisons, not a ratio of independent medians. Faults and holds remain in the full dataset but not in these positive-outcome medians. Candidate timing excludes producer costs; no amortized lifecycle savings are inferred. Native C has roughly 74–76% lower median internal time but only 7–10% lower median process-inclusive time. Python internal reuse is slower by roughly 79–108%, while process-inclusive ratios are near equality. The measured scopes differ; the experiment does not separately isolate interpreter startup or attribute the residual to a single cause.

Across eleven scenario medians per family, direction agreement across invocations is 5/11 (Python process), 10/11 (Python internal), 7/11 (C process), and 8/11 (C internal). The first interrupted run yielded no complete data; later checkpointed execution retained every accepted pair and separated collection segments. Interrupted collection, shared host variability, three repetitions per scenario, a trusted local store, a same-author oracle and small constructed inputs limit the interpretation. Integrity checks do not authenticate a malicious producer, and atomic replacement is not proof of crash durability. See the complete receipt, condensed results and evidence custody for the 44 scenario-level records, all raw worker results, reproduction sources and five new figures.

### Receipt transport and validation costs: Stage B3

A prospectively frozen loopback experiment adds actual TCP/HTTP transfer and HMAC-SHA256 verification to the four-module real-tool fixture. A same-process server thread supplies canonical JSON envelopes with 1,404 or 263,548 body bytes; the additional padding adds no assurance. The public synthetic key does not establish independent producer authority. Across four cohorts of 54 pairs, all 1,536 detector-output comparisons match the frozen reference, including fallback when a tag is invalid, a correctly tagged receipt has the wrong context, or the receipt is absent. Unknown closure causes full execution. All 24 revoked pairs avoid both request and execution. Per cohort, 192 full candidate calls versus 132 guarded calls.

| Mechanism | Small body: first / repeat | Large body: first / repeat |
|---|---:|---:|
| CPython compile | 5.097 / 4.955 | 13.503 / 13.773 |
| Native C compile/run | 0.622 / 0.616 | 0.603 / 0.612 |

Each entry is a median of twelve paired positive-outcome candidate elapsed-time ratios, guarded/full; the same group has 48 full versus 27 guarded detector calls. All 48 Python positive pairs across the four groups are slower with reuse. Native C favors reuse in 36 of 48 positive pairs, not universally. In the repeat, the Python median validation phase increases from 0.047 to 1.126 ms as payload size grows; C increases from 0.094 to 1.275 ms. Transfer medians also vary, but are separate from validation medians; they cannot be added to other group medians to reconstruct a total. The C shared-valid scenario requires every detector to rerun, with repeat median ratios near one (0.979 and 1.022); apparent timing advantage does not imply avoided verification. Producer and signing costs are recorded separately, outside candidate timing. No amortized lifecycle saving is inferred.

This experiment isolates a bounded transport/validation mechanism on one Linux host. It is not a remote deployment, independent producer, secret-management test, TLS or WAN measurement. Padding size is artificial; three repetitions per scenario, constructed inputs and a same-author reference limit generality. See the complete receipt, condensed data and custody index. All observations, raw envelopes, source and three figures are retained.

### Concurrent candidate verification: Stage B4

The prospectively frozen concurrent experiment compares full repetition with guarded reuse across six-candidate batches, one, three or six candidate workers, three workload mixes, two actual verification mechanisms, and two invocations. Each candidate retains the B1 sequential obligations, while a thread pool permits overlap among candidates; native C subprocesses can run concurrently. The same local host exposes five affinity CPUs and a cgroup quota of four CPU-equivalents. All 108 paired batches reconcile, including 4,896 per-detector checks and 288 candidate-level fault detections across arms. Unknown closure forces full execution and revoked authority prevents candidate execution. Each batch mix contains a fault, so this is complete qualification work, not successful delivery throughput.

| Native C mixed batch | Batch elapsed ratio first / repeat | CPU time ratio first / repeat | First detected fault ratio first / repeat |
|---|---:|---:|---:|
| 1 worker | 0.531 / 0.525 | 0.532 / 0.525 | 0.453 / 0.441 |
| 3 workers | 0.620 / 0.587 | 0.501 / 0.474 | 0.173 / 0.170 |
| 6 workers | 0.907 / 0.824 | 0.485 / 0.468 | 0.554 / 0.519 |

Each entry is the median of three paired guarded/full ratios, not the ratio of group medians. The mixed batch runs 20 full versus 10 guarded detectors at every worker limit. CPU savings remain near one-half, but the batch elapsed advantage narrows with higher concurrency. At six workers first-fault latency also loses much of the relative benefit observed at three workers. Full execution itself becomes faster with overlap; the smaller guarded workload has fewer opportunities to benefit. This is a mechanism-consistent interpretation, not isolated causal attribution. In contrast, shared changes require 24 calls in both arms and all six native C shared-cell elapsed medians exceed one; Python's shared and mixed cells likewise all exceed one. The Python local case reduces calls from 24 to 3 but favors reuse in only three of six scenario medians, with no stable direction across repetitions at any worker count. These are bounded observations, not population frequencies.

Batch elapsed, summed candidate service spans (which overlap), parent-plus-child CPU time and first detected fault measure distinct things. They cannot be substituted for each other or for provider billing. Baseline production and candidate setup are outside batch timing; no amortized lifecycle advantage follows without workload attribution. First detected fault is not notification, repair or release, and the fixture deliberately does not cancel remaining work. Three trials per cell, one host, same-author oracle, synthetic workload mixes, local shared-memory receipts and no independent producer limit the conclusions. The complete execution receipt, condensed results and custody index preserve the absolute observations, paired ranges, raw candidate and command records and six reproducible figures.

### Observed public workflow records: Stage B5

The prior experiments manipulate mechanisms under controlled local conditions. A separate prospectively frozen external sample measures actual provider-record interval structure, without claiming a counterfactual intervention. Three public projects were selected before collecting run records: Case O, Case P and Case Q. For each, the first three distinct runs in the returned order of completed November 2026 push runs were selected. All nine selected runs advertised one attempt, and all 75 job records were retrieved through attempt-specific endpoints. All jobs and runs happened to be successful. The nine records represent only five distinct project/head combinations, not nine independent changes.

| Public workflow | Jobs | Sum of job elapsed (min) | Job envelope (min) | Sum / envelope | Peak overlapping intervals |
|---|---:|---:|---:|---:|---:|
| Case O / comparison workflow | 4 | 11.93 | 11.70 | 1.02 | 2 |
| Case O / lint and format | 1 | 0.73 | 0.73 | 1.00 | 1 |
| Case O / documentation | 2 | 1.93 | 1.50 | 1.29 | 2 |
| Case P / CI | 23 | 44.55 | 5.35 | 8.33 | 23 |
| Case P / CI | 23 | 44.42 | 6.93 | 6.41 | 23 |
| Case P / release | 18 | 32.60 | 3.07 | 10.63 | 17 |
| Case Q / static analysis | 1 | 8.60 | 8.60 | 1.00 | 1 |
| Case Q / dependency workflow 1 | 2 | 9.07 | 4.72 | 1.92 | 2 |
| Case Q / dependency workflow 2 | 1 | 1.30 | 1.30 | 1.00 | 1 |

In Case P's sampled release workflow, 18 job records sum to 32.60 minutes while the earliest-start to latest-end envelope is 3.07 minutes. The observed overlap excess is 29.57 minutes; the uncovered interval within that envelope is two seconds. In exact seconds, from a same-author readback of the retained records [reported on issue 16](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/16#issuecomment-7645599816), the aggregate A is 1,956 s, the union U 182 s, the envelope E 184 s, the overlap excess O 1,774 s and the uncovered interval G 2 s. So A = U + O and E = U + G, and O = A − E + G = 1,956 − 184 + 2. The overlap excess comes from the seconds; subtracting the rounded minutes gives a slightly different value. The peak is seventeen simultaneously overlapping positive-duration job-record intervals. These are timestamp-derived quantities, not allocated CPU, billed runner minutes or a measured DAG critical path. In contrast, Case Q's sampled static-analysis workflow has a single job whose elapsed sum equals its envelope. The sample shows that the difference between aggregate recorded elapsed and wall-clock envelope can be material in real workflows, not just in a constructed experiment; a purposive sample does not show how often. It does not establish that any job is redundant, that removing a job would shorten the run, or that a particular optimization is economical.

All nine attempts satisfy \(A=U+O\) and \(E=U+G\), with interval merging independently cross-checked by a sweep-line calculation in the same analysis. Attempt run-record spans are retained separately from job envelopes; one-second differences between selection and attempt metadata are recorded, not attributed to a particular cause. The sample is purposive, small, clustered, completed-push-only, and contains no retries or failures. See receipt and limitations, raw records and summary, reproducible analysis, and figure. This is external observational evidence, not an independent replication of the reuse experiments. Retry, invalidation, actual billing and representative outcome evidence remain open.

![Interval accounting for one observed 18-job workflow in exact seconds: aggregate 1,956 s made of a 182 s union and 1,774 s overlap excess; union 182 s; envelope 184 s made of the union and 2 uncovered seconds](../../figures/08-b5-interval-accounting.svg)

*Aggregate view drawn from the cleared values in [08-field-aggregates.json](../../figures/data/08-field-aggregates.json) and checked against this section by [the figure module](../../figures/fig_08_field_aggregates.py). It is not a copy of the original per-job chart, which stays outside this repository with the per-job timings.*

### Adverse observations and sampling limits: Stage B6

A separate failure, cancellation and retry sampling protocol retained the same projects, November 2026 window and push trigger. Of eighteen planned strata slots, only two were filled: two single-attempt Case O lint failures. Their recorded job durations are 55 and 64 seconds (119 seconds combined); both single-job envelopes equal the job durations. All nine selection queries succeeded, but the cancellation queries returned no runs, and no retry was advertised among the first thirty completed results per project. This is sampling missingness, not proof that no cancellations or retries occurred. The two observed failed jobs establish elapsed recorded work, not the cost of repair, wasted effort or a counterfactual alternative. Receipt and raw selection/attempt data retain all empty strata and both failures. A separately frozen PR-event study can examine a different demand surface without replacing the original observations.

### Adverse PR histories and evidence-quality limits: Stage B7

A separate frozen PR-event sample retains the same three projects and November window but changes the trigger. Thirteen of eighteen slots were filled, covering fifteen advertised attempts and 214 job records. The rosters reconcile, but complete timing evidence is not uniformly available.

| Attempt conclusion | Attempts | Empty rosters | Invalid timing withheld | Measurable nonempty attempts |
|---|---:|---:|---:|---:|
| Failure | 6 | 2 | 1 | 3 |
| Cancelled | 5 | 0 | 2 | 3 |
| Action required | 2 | 2 | 0 | 0 |
| Success | 2 | 0 | 0 | 2 |

Four recorded completion timestamps precede their corresponding starts by one second. Three affected attempts therefore have no complete duration metrics; the raw values and job counts are retained. Twenty records have zero-length intervals. Neither clamp negative values nor interpret absence of records as zero actual cost.

For the three measurable failed attempts, recorded successful-job durations sum to 2,408 seconds and failed-job durations to 2,442 seconds. For three measurable cancelled attempts, the corresponding successful and cancelled sums are 3,460 and 10,207 seconds. These are job-record intervals, not measured repair expenditure, avoided work or proof that successful jobs can be reused. The eight measurable nonempty attempts collectively record 23,703 job-seconds, not a total for all fifteen attempts. The same issue 16 readback attributes the remainder to the two successful attempts, which record 5,186 seconds over 35 job records. The measurable subtotals are therefore 4,850 seconds for failure (47 job records), 13,667 for cancelled (54) and 5,186 for success (35), over 136 job records in all. The seven attempts with empty rosters or invalid timing were not rerun, and no cost is imputed to them.

The two selected two-attempt workflows both report action_required with zero job records in their first attempt and success with 28 or 7 jobs in the second. Their second run_started_at timestamps are 108,983 seconds after the first attempt's updated_at. No cause, human intervention duration or repeated executed test work is established. Two other failed attempts report no jobs and long run-record spans; metadata duration is not evidence of allocated work.

This external sample makes the earlier distinction between evidence availability, evidence validity and economic attribution concrete. See receipt, summary and original responses and figure. The nine project/head combinations are not independent draws; selection is purposive, retry selection limited to first thirty completed records, and no population or causal inference is warranted. No actual repeated executed verification sample has yet been obtained.

![Adverse PR attempts by conclusion: failure 3 measurable, 1 invalid timing, 2 empty; cancelled 3 measurable, 2 invalid timing; action required 2 empty; success 2 measurable. Measurable job-seconds 4,850, 13,667 and 5,186, total 23,703 over 8 attempts](../../figures/08-b7-adverse-attempts.svg)

*Aggregate view from the same data file and checks. Seconds are summed only over the eight measurable attempts.*

### Retry number is not execution multiplicity: Stage B8

A separately frozen expanded retry sample inspected up to 300 completed PR run records per project (681 distinct project/run records returned). Six selected advertised retry histories all come from the same Case O head; the other two project prefixes supply no selected retries. All twelve advertised attempts and 46 job records reconcile. Two histories reuse the exact B7 observations, so the samples cannot be added as independent evidence.

Every first attempt reports action_required and no returned jobs; every second attempt reports success. No selected history meets the requirement of nonempty earlier and later rosters with an exact repeated job name. One second attempt has a negative one-second job interval, so its complete duration is withheld. The five measurable second attempts record 5,311 job-seconds; empty first rosters and metadata gaps do not establish zero earlier actual cost or the cause of the gap. This targeted negative result reinforces that the attempt counter alone does not establish repeated executed verification. It does not establish rarity of such repetition in the wider population. Receipt, summary, and figure retain the exact selected histories, unfilled slots, invalid interval and bounded interpretation.

![Retry histories: six earlier attempts all with empty rosters; six later attempts, five measurable recording 5,311 job-seconds and one with invalid timing; no history meets the repeated executed work criterion and two overlap the adverse-attempt sample](../../figures/08-b8-retry-histories.svg)

*Aggregate view from the same data file and checks. It shows rosters and timing dispositions, not per-history durations.*

### Same workflow, different verification subject: Stage B9

Two previously selected successful Case P CI runs on adjacent revisions provide a source-bound external case. Both have 23 matching job names; both use byte-identical declared workflow source. Complete nontruncated provider tree maps, fetched by explicit root IDs, and commit comparison identify exactly two changed leaf blobs: one implementation file and one regression test. Nine of eleven captured source pairs are unchanged; two are changed.

| Selected job | Earlier / later recorded seconds | Declared verification scope |
|---|---:|---|
| Formatting | 7 / 9 | Workspace-wide formatting |
| Documentation | 20 / 23 | Workspace documentation generation with warnings denied |
| Native test | 45 / 45 | Workspace builds, optional regular-expression-engine tests and additional checks |

All three selected job labels and step-name/conclusion sequences agree, and all are successful on both subjects. However, the changed implementation belongs to a declared workspace member; the changed test is relevant to integration verification, although exact module registration and test execution were not independently traced. A documentation job can consume implementation code. The unchanged workflow, lockfile and scripts do not establish equivalence of the verification subject. Mutable runner/toolchain/action references and package installation add unresolved context identity. No complete transitive input closure, executed command logs, or independent provenance was established. Neither job-name repetition nor equal timing demonstrates waste or safe reuse.

See bounded source trace and limitations, tree reconciliation, job summary and custody. This supports a conservative decision boundary, not an optimization of the external project.

## Return to the engineering decision

[Chapter 8](../chapters/08-lifecycle-portfolio-economics.md) · [Harbor Dispatch decision 8](../practice/harbor-dispatch-case.md#8-portfolio-economics-compare-eligible-outcomes) · Evidence custody · [Contents](../README.md)
