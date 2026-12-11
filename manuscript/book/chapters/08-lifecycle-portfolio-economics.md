# Chapter 8: Lifecycle and Portfolio Economics

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Qualified human technical and editorial review required before final publication; final publication not authorized.*

*Evidence note: the reported chapter experiments cannot be reproduced from the supplied materials. Worked calculations and separate instructional laboratories can be checked directly.*

**What you will learn:** distinguish expenditure, resource use and consequence; reconcile costs without double counting; recognize cross-repository capacity constraints; evaluate the economic value of reuse and additional assurance; account for finite quotas, transition and retirement; and compare eligible alternatives under uncertainty.

The previous chapters established how to obtain applicable evidence, manage delivery capacity and verify actual product outcomes. This chapter brings those decisions into a single economic frame. Conditional cost models are not measured financial returns.

## 1. The budget alert is not the diagnosis

A budget alert alone does not establish an invoice, cost attribution or delivered change. Recorded job intervals also have a narrower measurement boundary.

These observations in the constructed scenario suggest several investigation paths, not a single diagnosis. Cash budget, included allowance, quota and shared capacity are distinct constraints. A free runner may still occupy scarce equipment or delay another task.

Before optimizing expenditure, identify the actual scarce resource and the outcome the proposed intervention must preserve.

## 2. Three economic views of the same activity

The formal accounting model distinguishes three views that should be reconciled, not added together indiscriminately.

| View | Question | Examples |
|---|---|---|
| Cash and allocation | What was paid or allocated, and to whom? | Invoices, subscription fees, credits, wages, storage, equipment |
| Resource quantities | What capacity was occupied or consumed? | Runner-seconds by class, active person-time, model tokens, quota units, storage-time |
| Incremental decision value | What future cost or benefit changes if we choose another eligible route? | Avoidable charges, displaced work, delayed value, maintenance, incident consequences |

A prepaid subscription may have no marginal cash charge for one additional use within the allowance. It can still have opportunity cost if that use prevents a more valuable required action before the next renewal. Allocating a share of the fixed subscription expense to a task is useful for accounting, but the allocation is not a new cash expense.

Similarly, issue age is not active labor. A review may wait for an owner for several days without consuming that many person-hours. A runner's job interval does not establish CPU work or allocated core-hours. Delayed revenue is not automatically lost revenue.

Maintain one economic event with a native unit, interval, cost center, activity tag, source identity, evidence class and allocation basis. Rework and maintenance can be useful activity tags for recorded compute and labor, but must not become additional charges for those same recorded quantities. Preserve failed, superseded and cancelled attempts, and distinguish unobserved amounts from zero.

### Occupied work and elapsed time

For valid observed job intervals [s_j,f_j], define aggregate recorded job duration A, busy-time union U and envelope E (the envelope is defined only for a nonempty roster):

$$
A=\sum_j(f_j-s_j),\quad U=\left|\bigcup_j[s_j,f_j]\right|,
\quad E=\max_j f_j-\min_j s_j.
$$

Both A and E are at least U. Neither E nor U is necessarily the dependency critical path. Ready time, precedence and actual capacity must be established separately. A is aggregate observed job-seconds, not a bill or CPU time; A−U is multiplicity-weighted overlap and E−U is uncovered time within the job envelope. Use the same algebra for log intervals only when explicitly labeled as log coverage. A provider run-record span (created_at to updated_at) is a separate quantity and must not be substituted for the job envelope.

A returned job roster can have overlapping intervals and uncovered gaps. Neither a small gap nor a large one establishes scheduler waiting without additional evidence. Different subjects, obligations and recording boundaries prevent an automatic matched comparison.

For a separate constructed example, consider three intervals in seconds: [0, 40], [10, 50], and [60, 80]. The sum is 100, union 70, envelope 80, overlap excess 30 and uncovered time 10. This is instructional arithmetic, not a replacement measurement.

The research-date GitHub billing appraisal distinguishes per-job rounding, runner SKU, included allowance, public standard runner exemptions, larger runners and storage. For an illustrative meter that rounds each job upward to a minute, two jobs of 61 seconds each count as four metered minutes, whereas a single 122-second job counts as three. Both contain 122 recorded job-seconds. This constructed arithmetic does not establish that combining the jobs is lawful, changes actual cash, or matches any historical account contract.

The [Bouzenia and Pradel study](https://software-lab.org/publications/icse2024_workflows.pdf) (Sections 3.1–3.3 and 6) examines workflow runs across repositories, estimating VM costs from job intervals and the historical pricing model. Hardware specifications are assumed, storage is not measured, and some job classifications are unresolved. The [GHALogs dataset](https://2025.msrconf.org/details/msr-2025-data-and-tool-showcase-track/1/GHALogs-Large-scale-dataset-of-GitHub-Actions-runs) provides another log corpus, not complete account billing or labor evidence. These are external sources; this edition does not reproduce either corpus.

## 3. Cost attribution is itself an evidence problem

A reported local attribution experiment checked allocation and missingness. A synthetic invoice line of 1,000 cents can be allocated 600 and 400 cents without changing the original total. Adding another unit is rejected. A separate negative credit of 200 cents remains a signed event, not an unsigned discount to be counted twice. Missing amounts cannot be allocated as known zero.

For four recorded labor intervals, the naive sum is 190 person-seconds, but unioning intervals per actor yields 160. The naive sum overstates that recorded occupation by 18.75% relative to the union. The union still does not establish attentive work or a defensible allocation of overlapping effort among activities.

The follow-up provenance experiment adds nine controls, repeated twice. It refuses known aliases, unrecognized locators, inconsistent amounts or currency and conversion of missing values to zero. Yet a poisoned source catalog can admit a forged fresh identity and raise the known fixture subtotal from 800 to 1,800 cents. Unique keys and transaction constraints are useful but cannot manufacture authentic source authority.

Missingness matters even for signed accounting. If a known subtotal K has a remaining signed component in [l,u], the complete total is bounded by:

$$
K+l\le C_\mathrm{total}\le K+u.
$$

For known 100 units and a possible credit between −50 and zero, the total lies between 50 and 100. The known subtotal is not a lower bound. If there is no justified completeness or finite bound, report that limitation rather than supply a point estimate. Keep currencies separate unless an explicit conversion contract and time are established.

The local accounting controls establish mechanisms and counterexamples, not an accounting system ready for production use. They illustrate the same principle as Chapter 3: identity, scope and trust precede aggregation.

## 4. Optimize the portfolio, not just a repository

Repositories share reviewers, native targets, model access and human attention. An intervention may improve one local metric while making another repository's necessary work wait.

Consider a newly constructed single-resource example. A low-priority producer requires three time units and unlocks a high-priority consumer requiring two. An independent task needs four units. With all available work released at time zero, completing the independent task first delays the consumer until time nine. Running producer and consumer first completes the consumer at five and the independent task at nine. Both schedules occupy nine units and finish the portfolio at nine. Their individual delays differ. If the consumer's benefit is urgent, prioritizing the producer may matter more than its local rank suggests. If the independent task has a binding deadline, the first schedule may be the only eligible one.

The useful comparison includes dependencies, eligibility and capacity rather than repository labels alone.

~~~mermaid
flowchart LR
  A[Repository A producer] --> B[Repository B consumer]
  C[Repository C independent task] --> R[Shared scarce resource]
  A --> R
  B --> R
  R --> O[Portfolio completion and delay]
~~~

*Conceptual dependency and resource-sharing illustration; not a measured scheduler.*

For independent jobs with common release time on one machine, positive weights w_i and known service times p_i, ordering by increasing p_i/w_i minimizes weighted completion. An adjacent interchange proves the local rule: placing i before j incurs an additional cross-term w_j p_i; reversing them incurs w_i p_j. The first is no worse when p_i/w_i is no greater than p_j/w_j. The proof does not extend unchanged to release times, dependencies, parallel resources, unknown duration or eligibility constraints.

A weighted delay objective can be useful where weights express legitimate priorities, but tail delay and unfinished scope remain separate outcomes.

### Constructed scheduling comparisons

The initial research evaluated 112 schedules, including 88 within-capacity contrasts against FIFO: 46 improved weighted delay, 22 worsened it and twenty tied. In the spare-capacity case, priority made no difference. In the adverse case it worsened the weighted objective. This refutes a universal ordering rather than establish a rate at which priority helps.

The seeded portfolio model then compares five policies across 100 generated workloads with 24 candidates each. CPU, native and review capacities are separate. All mandatory work eventually drains, but the common observation horizon is 120 units.

| Alternative vs FIFO | Weighted delay better / worse / tie | Worse maximum delay | Fewer completed at horizon |
|---|---:|---:|---:|
| Priority | 86 / 0 / 14 | 45 | 19 |
| Priority with aging | 77 / 7 / 16 | 22 | 10 |
| Shortest estimate | 53 / 30 / 17 | 40 | 25 |
| Aging plus overhead | 19 / 80 / 1 | 98 | 76 |

The positive priority outcome is real within this constructed workload family. Its deterioration in tails and horizon completion is equally real within the model. A single unit of per-stage overhead in the final policy is enough to change many rankings. It is a sensitivity assumption, not the measured cost of a controller.

The aging policy also permits a ready wait of 155 despite an aging threshold of 25 in one runner-bound case. A priority rule does not create service capacity. A fairness guarantee requires a feasible service contract, not only a priority score.

These 500 trajectories and 12,000 candidate-policy records are paired generated data, not independent production measurements. Preserve unfinished-at-horizon work and blocked time separately when measuring this model. Do not call a policy cheaper merely because it has completed less work at the measurement cutoff.

## 5. Evidence reuse must earn its overhead

Chapter 3 established the validity conditions for reuse. Those conditions themselves require work: identify relevant inputs, compute keys, verify receipts, maintain discovery and establish current authority.

With common baseline cost S, detector costs c_i, evidence validation costs H_i, fixed discovery and maintenance M and invalidated indices I:

$$
C_\mathrm{repeat}=S+\sum_i c_i,\qquad
C_\mathrm{reuse}=S+M+\sum_i H_i+\sum_{i\in I}c_i.
$$

The reuse route is cheaper only if the cost of avoided detector executions exceeds its additional validation and maintenance costs. This comparison is conditional on equivalent mandatory assurance and legitimate admission.

A reported same-author local experiment found that guarded reuse could reduce detector calls while increasing measured duration for cheap predicates. An incomplete key also admitted planted faults. The original data are not included; the following table is a separate stipulated arithmetic example, not a reproduction of the experiment.

| Route | Stipulated detector calls | Wrong decisions (stipulated) | Stipulated elapsed units |
|---|---:|---:|---:|
| Full repeat | 100 | 0 | 10 |
| Guarded reuse | 75 | 0 | 30 |
| Naive reuse | 50 | 3 | 20 |

In this constructed example, guarded reuse avoids 25 of 100 calls (25%) but takes three times as many elapsed units. The naive route is ineligible because it admits planted faults. Fewer calls do not establish lower total elapsed time or equivalent assurance. The separate reported experiment had an unsuccessful preliminary attempt and does not establish the isolated cause of timing differences.

### From cheap predicates to expensive obligations

The [technical companion](../reference/08-evidence-companion.md) summarizes reported local sensitivity experiments and provides guidance for interpreting provider records. Read the following synthesis as a progression of questions, not a single pooled experiment.

A reported same-author sensitivity experiment found guarded reuse slower at low detector cost and faster at selected higher costs. One intermediate setting reversed its aggregate ranking between invocations; a retained-pair sensitivity calculation also reversed the first-run ranking. The measurements are not distributed. Different harnesses used different workloads and key representations, so a fixed production crossover cannot be inferred.

Next, vary the mechanism and measurement boundary before selecting a policy:

| Evidence campaign | Decision-relevant result | Qualification boundary |
|---|---|---|
| [Factorial work](../reference/08-evidence-companion.md#expanded-scenario-experiment-interactions-not-a-single-crossover) | Reported results show ranking reversals as topology and validation cost vary. | Constructed CPU work; incomplete key fails safety control. |
| [Actual compilation](../reference/08-evidence-companion.md#actual-compilation-and-native-verification) | Reported native reuse sometimes favored unchanged or local-change workloads; lighter checks did not consistently benefit. | Matched local timings; distinct obligation families; exact ratios and sample sizes restricted. |
| [Persistent receipts](../reference/08-evidence-companion.md#persistent-receipts-and-the-measurement-boundary) | Reported native internal advantage narrowed when process overhead was included. | Candidate-only boundary; producer costs separate; exact ratios and sample sizes restricted. |
| [Transport](../reference/08-evidence-companion.md#receipt-transport-and-validation-costs) | Reported reuse was slower for syntax checking; native compilation sometimes favored reuse. | Local artificial transport, no independent producer; exact ratios and sample sizes restricted. |
| [Concurrency](../reference/08-evidence-companion.md#concurrent-candidate-verification) | In a mixed native batch, reported elapsed benefit narrowed as concurrency increased. | Fault-containing constructed workloads; exact ratios and sample sizes restricted. |

The original timing comparisons use guarded/full ratios at the named boundaries; a ratio below one favors reuse. These are reported same-author observations, not reproduced by this edition. The numerical vectors and sample sizes are restricted, preventing a quantitative assessment here. Distinct scopes cannot be pooled as a common success probability. The companion preserves favorable, adverse and inconclusive directions, not claims about prevalence or production effect sizes.

The practical insight is not simply that expensive checks should be cached. When the detector is cheap, validation can cost more than repetition even with no candidate execution. When changed inputs invalidate most obligations, little work remains avoidable. When the full route parallelizes well, avoided CPU need not translate into equivalent elapsed-time savings. A cheaper candidate-consumer measurement may also exclude the initial producer cost. A safe economic comparison must include the relevant boundary and expected volume, including invalid receipts and fallback.

### From controlled mechanisms to provider observations

Provider records can support different propositions depending on what was actually observed. The following table is a reading guide for possible record types, not a report of sampled projects or empirical outcomes.

| Record type | Interpretation | Decision limit |
|---|---|---|
| [Overlapping job intervals](../reference/08-evidence-companion.md#interpreting-overlapping-execution-intervals) | Job intervals may overlap or omit periods of activity. | No matched intervention, billing or retry economics follows. |
| [Sampling failures and cancellations](../reference/08-evidence-companion.md#adverse-observations-and-sampling-limits) | Distinguish observed failures from missing or unfilled sampling strata. | Empty strata do not establish absence of failures, cancellation or retries. |
| [Incomplete execution records](../reference/08-evidence-companion.md#incomplete-execution-records-and-evidence-quality-limits) | Distinguish missing rosters from valid intervals; exclude invalid timings from sums. | No complete total follows when attempts are missing. |
| [Targeted retries](../reference/08-evidence-companion.md#retry-number-is-not-execution-multiplicity) | Identify actual repeated jobs and effective inputs across attempts. | Attempt numbers alone establish no repeated execution. |
| [Adjacent source revisions](../reference/08-evidence-companion.md#same-workflow-different-verification-subject) | Compare consumed inputs as well as workflow configuration and job names. | Static tracing alone cannot establish semantic closure or reuse permission. |

The mathematical interval relationship does not require a historical sample: aggregate job duration may exceed the envelope when jobs overlap, and equals it for one valid job. The interpretation rules above are conditional. They establish no population frequency, complete cost, causal retry economics or safety of reuse.

For a proposed reuse intervention, first establish which obligations are actually satisfied by unchanged evidence. Then measure full and guarded costs across the same offered population, including discovery, validation, producer work, fallback and maintenance. Observe both resource and delivery endpoints. Retain the simpler route if the guarded alternative cannot establish comparable assurance or a justified economic advantage.

The practical implication is to measure the real validation overhead and the real avoidable work. A simple repeat can be the cheapest eligible method for a small predicate. A costly native or semantic obligation may justify more sophisticated reuse, but only after the validity contract is established.

### A valid receipt can become stale before it is consumed

The admission race and generation race experiments execute two-connection SQLite interleavings. A snapshot-only mechanism incorrectly admits five changed-state cases; a conditional transaction refuses them while accepting unchanged state. A value-only mechanism then incorrectly admits revoke/restore, head-away/back and duplicate-consumption cases. Comparing a monotonic generation and unused state within the same transaction rejects those three while retaining the positive.

These are twenty constructed observations repeated locally. They require trusted state, complete generation increments and atomic consumption in the same database. They do not establish real distributed fencing, external revocation freshness or cryptographic authority. Revalidation and coordination are real mechanism costs, not optional bookkeeping when they are necessary for the proposition.

## 6. Allocate finite access without hiding infeasibility

Agent access and native runner capacity can renew in windows rather than behave like an unlimited marginal expense. Once a nonrefundable action consumes quota, cancellation may release the active worker without restoring that quota.

In this stipulated quota model, let Q_k be the available quota in window k and q_i the charge attributed to action i at its start, including any applicable charge for cancelled attempts. Actual charge timing and cancellation treatment require the provider's meter contract:

$$
\sum_{i:\,\mathrm{start}(i)\in k}q_i\le Q_k.
$$

A scheduler cannot fit an indivisible required operation of three units into any remaining window with fewer than three units unless an eligible fallback exists. That is a feasibility constraint, not a question of finding a more attractive priority score.

The supersession model compares immediate optional diagnostics with cancellation, deferral and reservation. Four final obligations remain mandatory; only superseded optional diagnostics may be cancelled. Across 72 matched groups:

| Alternative vs immediate | Less work | Less final delay | More final delay | Fewer finals at horizon |
|---|---:|---:|---:|---:|
| Cancel superseded | 44 | 44 | 0 | 0 |
| Defer optional | 72 | 44 | 16 | 4 |
| Reserve final and cancel | 48 | 48 | 0 | 0 |

Deferral avoids work in all modeled groups but increases delay in sixteen. Early completed diagnostics are stipulated to eliminate later repair work in selected conditions. The reservation policy has idealized short-horizon arrival information. Every final eventually completes in this finite model, and none is a real admitted product.

The impossible-quota model extends the experiment to 216 cases with zero windows, indivisible demand and an explicitly stipulated equivalent fallback. It yields 84 holds: 78 are impossible without fallback, six are possible but capacity was allocated elsewhere. Ninety-one use the stipulated fallback. Neither actual fallback equivalence nor its price was measured.

For example, windows with capacities [0,4,0] can spend the middle window on two optional actions of two units each, leaving a required three-unit operation unserved. Reserving that operation first preserves its completion but may postpone both optional actions. This is a constructed counterexample to treating all work as equivalent. If a supposedly optional diagnostic is actually required by policy or a hazard condition, cancelling it changes feasibility before economics.

The distinction between an infeasible task and a poorly allocated feasible task is central to good operator guidance. The first needs a legitimate change in resources or scope, an authorized fallback or a hold; the second needs evidence of better allocation.

## 7. Value additional assurance incrementally

Mandatory assurance defines the feasible set. Optional additional detectors can be compared by their marginal value, including false alarms and costs.

Suppose p is the probability of a fault escaping the mandatory baseline over a defined exposure unit, q the conditional detection probability of a proposed additional control, L the consequence if it escapes, k additional cost and f expected false-alarm consequence, in compatible units. Under the stated simplified loss model:

$$
G=pqL-k-f.
$$

The values need actual calibration or clearly declared scenarios. The formula does not apply to a prohibited residual hazard as a permission to proceed.

For two optional detectors with conditional detection marginals a and b, their joint detection j is bounded without assuming independence:

$$
\max(0,a+b-1)\le j\le\min(a,b).
$$

The probability of an escaped fault remaining undetected is p(1-a-b+j). Two detectors with marginal sensitivity 0.6 each have union sensitivity anywhere from 0.6 to one. Under independence it is 0.84. Different authors or tools do not establish independence by themselves.

A constructed illustration: if baseline residual fault probability is 0.02 and loss 1,000 units, one additional detector with sensitivity 0.6 avoids twelve expected units of loss. At total cost and false-alarm burden ten, the expected gain is two. If residual prevalence falls to 0.005 with all else fixed, the gain becomes negative seven. These are stipulated values, not measured fault probabilities.

### Expected loss is not tail loss

For binary loss L with probability q and fixed cost k, the mean of the worst five percent of probability mass, including fractional quantile mass, is:

$$
\operatorname{CVaR}_{95}=k+L\frac{\min(q,0.05)}{0.05}.
$$

This tail measure answers a different question from expected loss. For a constructed example, a policy costing zero with 1% probability of loss 1,000 has expected loss ten and tail mean 200. A second policy with fixed cost 15 and no remaining loss has expected and tail loss 15. Expected loss favors the first, the tail measure favors the second. Neither supplies authority to accept a mandatory hazard.

A reported constructed dependence experiment found that some assumptions had no common expected-loss optimum across dependence states, that expected-loss and tail-loss optima could differ, and that minimax-regret choices could tie. The reported correction retains ties instead of assigning an arbitrary winner. The harness is not included.

These are constructed distributions, not real calibrated detector performance or incident frequency. They show why a recommendation should survive uncertainty in dependence, consequences and priorities before being declared robust.

Sometimes the next best investment is information. For a declared probability model over states theta and eligible actions a, perfect information has expected decision value:

$$
\operatorname{EVPI}=\min_a E[L(a,\theta)]-E[\min_a L(a,\theta)].
$$

It is an upper bound on the value of imperfect information under the same decision problem. A costly experiment whose possible results cannot change the choice may not be justified. Required evidence and independent assurance remain requirements regardless of this optional information calculation.

## 8. Count transition and retirement

An incumbent has future operating and maintenance costs; its historic construction expenditure is not a new marginal expense. A replacement brings construction, learning, transition, overlapping operations, compatibility, recovery and eventual retirement obligations.

A discounted incremental comparison over horizon H can use:

$$
\Delta V=-I_0+\sum_{t=1}^{H}\frac{B_t-C_t}{(1+d)^t}
+\frac{R_H}{(1+d)^H}.
$$

I_0 is initial investment; B_t and C_t incremental benefit and cost relative to continued operation; R_H incremental residual value or liability; d a consistent discount rate. This is a framework for stated assumptions, not a recommended rate. Resource availability may make even a favorable investment infeasible.

The transition experiment evaluates 288 parameter cells and four alternatives, with 224 of 1,152 dispositions ineligible. Continue, simplify, consolidate and retire have 187, six, 23 and 73 winner-set memberships respectively, including one tie. Retirement is eligible only when required service is preserved by an authorized substitute or an authorized obligation change permits its end. A transition that remains unfinished within the comparison horizon is excluded from that completed-transition comparison.

| Constructed condition | Continue | Simplify | Consolidate |
|---|---:|---:|---:|
| High load, five years, no discount or failure | 200 | 151 | 132 |
| Low load, ten years, no discount, with recovery | 120 | 131 | 185 |

Both rows use hypothetical abstract units and required-service retirement is ineligible. The result is a ranking reversal rather than a claim that modernization normally saves money. Old operation persists during transition; dual running, recovery and substitute obligations do not vanish when the project is approved.

The [SEI economic architecture method](https://www.sei.cmu.edu/library/using-economic-considerations-to-choose-among-architecture-design-alternatives/) provides a decision-oriented framework, not universal weights. The [empirical microservices-migration study](https://doi.org/10.1007/s10664-023-10308-9) identifies systemic and technical work in this architectural transition through qualitative analysis of 19 interviews and 215 Stack Overflow posts (76 questions and their answers) (abstract and methods). A [single-company microservices case](https://doi.org/10.1016/j.jss.2020.110710) reports an initial debt-proxy increase followed by slower growth. Neither supplies a transferable migration return.

The [technical-debt time study](https://research.chalmers.se/publication/511450/file/511450_Fulltext.pdf) (author manuscript, printed page 28, Figure 13 and discussion) reports 28.51% of time on the selected reported tasks attributed to debt in its replication, versus 23.1% of broader development time in the original. The replication does not establish the proportion for unreported tasks; neither self-reported measure is a recovered cash cost. [Borg and colleagues](https://doi.org/10.1007/s10664-026-10889-1) report no significant later manual evolution-time or code-quality difference in a selected two-phase assistant study (151 participants completing tasks across both phases; 75 in the downstream randomized trial, underpowered for small or moderate effects); absence of significance is not equivalence. Preserve this null alongside evidence of maintenance burden.

A sophisticated mechanism can justify itself at scale. The [SubmitQueue operational report](https://conf.researchr.org/details/icse-2025/icse-2025-software-engineering-in-practice/4/CI-at-Scale-Lean-Green-and-Fast) reports approximately 53% fewer builds per change, 44% lower weekly CPU hours and 37% lower weekly P95 waiting time in three monorepos (metric definitions in the [author preprint, §X-A–C, Figures 5–7](https://arxiv.org/html/2501.03440v1)). Its before/after scope do not establish an invoice return or a benefit for a small independent repository. Compare the actual workload and incumbent before borrowing the architecture.

## 9. Respect the constraints that change the economic question

The economic question depends on the intended effect, required evidence, consequence exposure and available authority. None of these quantities has a universal cost coefficient.

For applicable NASA projects, the [IV&V handbook](https://swehb.nasa.gov/spaces/SWEHBVD/pages/140640402/8.6%2B-%2BIV%2BV%2BSurveillance) reproduces NASA-STD-8739.8B §4.4.1.2, which distinguishes technical, managerial and financial independence. A cheaper same-author review cannot discharge an applicable independent obligation. The [FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software) issued in February 2026 concerns production and quality-management-system software in its specific medical-device context; it does not supply a universal product validation exemption. These are retained source appraisals, not a fresh determination of binding regulatory applicability.

### Repeated jobs are not yet redundant jobs

Two jobs may share workflow identity and named steps while differing in event context or consumed inputs. Without the actual checked-out bytes, obligation equivalence and authority, no avoidable-duplication claim follows.

Exclude invalid intervals from executed summation and report their missingness. Earlier metadata and later rosters can overlap rather than establish additional cost. Publication and user success remain distinct outcomes.

A defensible CI investigation should reward this kind of precise diagnosis rather than count every repeated name as waste.

## 10. Apply the method: make a portfolio investment decision

Choose one real decision: retain a pipeline, add a control, reuse evidence, change scheduling, move execution or replace a mechanism.

1. Specify the intended outcome, exact subject, mandatory evidence, authority and eligible demand. Separate safe hold from admitted scope.
2. Identify the actual incumbent and at least one meaningful simple alternative, including no change where eligible. Exclude options that cannot establish binding obligations.
3. Reconcile source identities, attempts, quantities, invoices, signed adjustments and missing observations. Keep resource, cash and consequence views distinct.
4. Measure applicable work, feedback and delivery delay, downstream quality, unfinished demand and portfolio displacement. Preserve actual capacity and dependent tasks.
5. Include migration, parallel operation, maintenance, recovery and exit. Test assumptions, optional risk and false-alarm costs; retain Pareto alternatives and ties rather than invent a universal weighted score.
6. Recommend only what the evidence warrants. Where a decision-sensitive observation is absent, identify the smallest useful acquisition or experiment. Seek independent evidence and legitimate approval where required.

This is a non-normative research method, not an authorization to change required checks, allocate hosted capacity or deploy a product. A comparison may end in no change, a targeted correction, a conditional investment or a hold. Each can be a successful investigation.

## 11. Test your reasoning

**Exercise 1. Reconcile an invoice.** A line of 1,000 cents is allocated 600/400, with a separate credit of 200 cents. Calculate the known total. Explain why an unrecognized alias and an unknown credit prevent an unqualified total.

**Exercise 2. Compare time views.** Two ten-minute jobs run simultaneously. What are aggregate occupation and envelope? Under per-job upward rounding, compare two 61-second jobs with one 122-second job. Why is neither calculation a bill?

**Exercise 3. Identify the portfolio constraint.** In the producer/consumer example, calculate consumer completion under independent-first and producer-first schedules. Explain why identical aggregate work and makespan do not imply identical value.

**Exercise 4. Evaluate guarded reuse.** In the stipulated table, calculate the detector-call reduction from 100 to 75. Explain why fewer calls do not establish elapsed savings and why the naive route is ineligible.

**Exercise 5. Preserve quota feasibility.** Three windows have capacities [0,4,0]. A required action needs three indivisible units; two optional actions need two each. Compare required-first and optional-first. What if every window has only two units?

**Exercise 6. Price optional assurance.** In the constructed marginal model p=0.02, q=0.6, L=1,000 and combined incremental cost ten. Calculate expected gain. Repeat at p=0.005. What if the control is mandatory?

**Exercise 7. Compare loss objectives.** Compute expected loss and CVaR95 for the binary example (1% chance of 1,000 loss) and the fixed-cost-15 alternative. Why can preferences differ legitimately?

**Exercise 8. Challenge duplicated activity.** Two events execute the same workflow and named steps at one reported head. In a separate constructed example their jobs occupy 100 and 140 seconds. What evidence would establish that retiring one preserves the necessary proposition? Explain why the 240 summed job-seconds do not establish savings.

**Exercise 9. Evaluate migration.** A replacement costs 80 units initially, saves 30 per year and requires 20 units of transition overlap in year one. Compute incremental net at years two and four, ignoring discount and residual value. Identify three conditions that could make it ineligible or reverse the ranking.

**Exercise 10. Decide whether to investigate further.** An optional scheduling mechanism has a favorable model result but no measured maintenance, actual equivalent-assurance comparator or portfolio capacity evidence. Design a minimal evidence acquisition that could change the decision. Explain what remains a hold.

[Worked solutions and feedback](../practice/08-economics-solutions.md)

## Engineering takeaway

Economics begins with comparable eligible outcomes and trustworthy accounting. Avoidable execution is only one component of lifecycle cost. Shared capacity, stale evidence, additional assurance, maintenance, transition and operational consequences may change the decision. Compare the burdens and intended outcomes of mechanisms satisfying the actual obligations; choose a justified alternative only when the evidence and uncertainty support the ranking, and otherwise retain an adequate incumbent or investigate further. Do not mistake the cheapest incomplete route for an improvement.

Chapter 9 investigates the procedural and authority constraints that determine whether an alternative is eligible in the first place.

[Chapter 9: Procedural efficacy and governance](09-procedural-efficacy.md) · [Chapter 7](07-product-quality.md) · [Contents](../README.md)

## Evidence and further study

The technical companion summarizes the reported controlled mechanisms and explains the limits of provider-record interpretation.

The economic models support conditional comparisons, not a universal reuse policy. Actual matched production process economics, invoices, active labor, agent usage, independent acceptance and delivered outcomes remain open. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 8](../practice/harbor-dispatch-case.md#8-portfolio-economics-compare-eligible-outcomes) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#8-portfolio-economics). [Laboratory 1](../practice/labs/assurance.md) explores the conditional reuse crossover; [Laboratory 2](../practice/labs/cadence.md) examines batching and queue capacity. Both use separate constructed fixtures, not additional empirical observations.
