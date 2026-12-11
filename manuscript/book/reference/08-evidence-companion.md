# Chapter 8 technical companion: evidence-reuse economics

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Qualified human technical and editorial review required before final publication; final publication not authorized.*

*Technical companion: reported experimental results, not independently reproducible from this edition.*

This companion summarizes reported same-author controlled experiments discussed in [Chapter 8, Section 5](../chapters/08-lifecycle-portfolio-economics.md#5-evidence-reuse-must-earn-its-overhead). The local timing experiments use constructed inputs rather than studied-project implementations. The provider-record guidance is conditional, not a report of sampled projects.

## Break-even sensitivity and subsequent evidence campaigns

The reported same-author follow-up varied synthetic detector service cost. At low cost, guarded reuse was slower than repetition in both invocations. Different harnesses, inputs and repetition boundaries prevent interpreting their ratios as one fixed overhead. No controlled decomposition of the overhead difference was performed.

At an intermediate workload the aggregate ranking differed between invocations, and omitting one paired observation solely for sensitivity analysis reversed the first-run ranking. The observation was retained in the original record and its cause is unknown. At higher synthetic workload settings most pairs favored reuse. Neither the intermediate nor higher-workload findings establish a stable production crossover.

These two experiments supply positive and negative observations for distinct constructed scenarios. They establish that fewer detector invocations need not reduce elapsed time, and that avoided detector work can exceed validation overhead in some measured conditions. They do not establish the prevalence, location or shape of crossover boundaries in real delivery workloads. Other combinations of detector cost, key construction, invalidation frequency, dependency topology, cache lifetime and execution environment remain research questions, not implied outcomes.

### Expanded scenario experiment: interactions, not a single crossover

The reported same-author factorial model varied synthetic detector service work, validation work, change extent, dependency topology and cache lifetime. Repeated executions reportedly agreed on non-timing outcomes against a same-author reference. The deliberately incomplete key admitted a planted fault; unknown closure forced execution and revoked authority held. These adverse controls were not included in cost ranking.

The original table summarized scenario-level median guarded/full elapsed-time ratios, with baseline creation included. Reported ranking depended on the cost of validation, dependency topology and extent of change. Some rankings reversed between invocations. The exact grid and outputs remain in private custody.

A complete change yielded no cache hits in the reported fixture, with some timings near equality. Conversely, cheap detectors combined with expensive validation could be slower even with no candidate execution. No durable timing advantage follows from fewer detector calls alone.

The mechanism findings support conditional engineering decisions, not a universal cache policy. The fixture covers a limited set of deterministic mutation sequences, synthetic CPU work and a same-author oracle. An adverse control changes context outside the represented input fields. Native tests, persistent storage, authenticated producers, distributed transfer, concurrent loads and actual billing remain separate research questions.

### Actual compilation and native verification

A reported same-author experiment compared full execution with guarded reuse using actual syntax-checking and native compile-and-execute tools on small constructed inputs. These verification obligations differ; only arms within the same obligation family can be compared. Reported comparisons matched a same-author reference, not an independent semantic oracle. An incomplete key admitted planted faults; unknown closure forced execution and revoked authority held. The adverse controls are not equivalent-assurance economic alternatives.

For selected unchanged or local-change workloads, the native obligation reportedly favored reuse; the lighter obligation did not consistently do so. Shared changes required full execution and yielded no repeatable advantage. Candidate-only work and baseline-inclusive cost are different quantities. These observations are from repeated matched local timings, not an appraisal of actual project performance. The detailed sample sizes, timing vectors and implementation record are restricted; no effect-size or prevalence claim is made.

### Persistent receipts and the measurement boundary

A reported extension of the constructed real-tool comparison stored baseline receipts locally and measured consumption in a separate process. The same-author reference reportedly agreed for the tested cases, including planted faults and missing, corrupt or incompatible receipts; revoked authority held. This is not evidence of authenticated remote provenance.

For the native obligation, the reported internal timing advantage narrowed when process costs were included; reuse for the lighter obligation could be slower. Ranking direction was not uniformly stable across repetitions. Producer work was outside candidate timing. An interrupted collection attempt did not yield complete data; later collection retained accepted pairs separately. The local store, small constructed inputs and same-author reference limit the result. Integrity checks do not authenticate a malicious producer, and atomic replacement is not proof of crash durability. Exact timing vectors, cohort sizes and commands are not distributed, so neither magnitude nor amortized lifecycle savings can be established here.

### Receipt transport and validation costs

A reported same-author loopback experiment added local transport and message-integrity verification with artificial payloads. Padding adds no assurance and a synthetic key does not establish independent authority. The reported controls distinguished invalid, incompatible and absent receipts, unknown closure and revoked authority.

Reuse reportedly slowed syntax checking, while selected native compilation cases favored reuse. Larger synthetic payloads increased validation duration; component medians cannot be summed to reconstruct an overall elapsed median. Shared changes can require every obligation to rerun. Producer and signing work lay outside the candidate timing boundary. Payload sizes, timing vectors and sample counts are restricted; these observations establish no effect size or lifecycle saving. This was not a remote deployment, independent producer, secret-management test or wide-area transport measurement.

### Concurrent candidate verification

A reported same-author experiment varied concurrency and the mix of constructed candidate workloads. Full repetition and guarded reuse were compared against the same-author reference; reported checks covered planted faults, full execution for unknown closure and holds under revoked authority. Fault-containing batches represent qualification work, not successful delivery throughput.

In a mixed native workload, reported elapsed benefit narrowed with greater concurrency even while resource-work savings remained substantial. Relative first-fault latency also changed. One mechanism-consistent explanation is that the full route can benefit more from overlap; the experiment did not isolate that cause. Shared changes required full work and could be slower with reuse. The lighter obligation did not consistently benefit even when calls were avoided. These directions are not population frequencies.

Elapsed batch duration, summed overlapping candidate spans, CPU time and first detected fault measure distinct endpoints; none is a provider invoice. Producer and setup work were outside batch timing. First detected fault is not notification, repair or release; the model did not cancel remaining work. A local host, constructed workload mixes, a same-author oracle and local receipts limit the interpretation. Worker configurations, exact counts and timing vectors are not disclosed; do not infer a quantitative advantage from this report.

### Interpreting overlapping execution intervals

When returned job intervals overlap, the aggregate interval sum can exceed the envelope. Inspect interval validity, completeness and subject identity before summation. Neither sum nor envelope establishes billed cost, CPU use, dependency critical path or the result of a matched intervention.

### Adverse observations and sampling limits

A sampling protocol should distinguish failures, cancellations, retries and unfilled strata. Empty strata do not establish absence of events across a provider population. Without complete comparable records, do not infer repair economics, billing or avoided cost.

### Incomplete execution records and evidence-quality limits

Treat an empty or unavailable attempt roster differently from a verified zero-work outcome. Exclude invalid timing intervals from the observed sum and report missingness. Valid observations do not establish a complete cost total, active labor or causal cancellation/retry economics if other observations are missing or invalid.

### Retry number is not execution multiplicity

To establish repeated execution, match actual jobs and their consumed inputs across attempts; an advertised retry count is insufficient. An earlier empty roster does not establish either execution or its absence. Retain unknowns and deduplicate overlapping observations rather than treating repeated retrieval as independent evidence. These rules establish no claim about the frequency of repeated work, cause, queue time, labor or billing.

### Same workflow, different verification subject

Matching workflow configuration and job names can coexist with changes to consumed inputs. Static tracing alone does not establish complete semantic closure, executed-work equivalence or safe reuse. Establish the actual qualification subject before claiming optimization or savings.

## Return to the engineering decision

[Chapter 8](../chapters/08-lifecycle-portfolio-economics.md) · [Harbor Dispatch decision 8](../practice/harbor-dispatch-case.md#8-portfolio-economics-compare-eligible-outcomes) · [Contents](../README.md)
