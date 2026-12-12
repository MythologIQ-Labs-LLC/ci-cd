# Chapter 8: Lifecycle and Portfolio Economics
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** distinguish expenditure, resource use and consequence; reconcile costs without double counting; recognize cross-repository capacity constraints; evaluate the economic value of reuse and additional assurance; account for finite quotas, transition and retirement; and compare eligible alternatives under uncertainty.

The previous chapters established how to obtain applicable evidence, manage delivery capacity and verify actual product outcomes. This chapter brings those decisions into a single economic frame. It develops the retained Chapter 08 research, without turning its conditional models into measured financial returns.

## 1. The budget alert is not the diagnosis

The historical portfolio investigation, Case K [case record], reported a 90% usage alert with eighteen days remaining in the relevant period. An owner usage export was requested. The original investigation did not authenticate the alert class, invoice or attribution.

A separate Case G run [source locator withheld] recorded thirteen jobs, 377 aggregate recorded job-seconds and a 74-second job envelope, with seven successes and six failures. This is evidence of recorded job intervals and a failed qualification context, not allocated runner time, a financial charge or a delivered change. In the same portfolio, Case L [case record] reports a large workflow inventory. Its public repository status was directly confirmed. Neither its workflow count nor its visibility establishes private expenditure.

These observations suggest several investigation paths, but not a single diagnosis. The organization may be approaching a cash budget, an included allowance, a model-access quota or a shared capacity limit. A free runner may still occupy scarce equipment or delay another task. An expensive check may establish an indispensable proposition.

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

Both A and E are at least U. Neither E nor U is necessarily the dependency critical path. Ready time, precedence and actual capacity must be established separately. A is aggregate observed job-seconds, not a bill or CPU time; A−U is multiplicity-weighted overlap and E−U is uncovered time within the job envelope. Use the same algebra for log intervals only when explicitly labeled as log coverage. A provider run-record span (created_at to updated_at) is a separate quantity and must not be substituted for the job envelope. See the [measurement vocabulary and recomputation receipt](../editorial/measurement-reconciliation-v0.17.md).

| Historical returned roster | Aggregate recorded job-seconds | Job envelope (seconds) |
|---|---:|---:|
| Case G [source locator withheld] | 377 | 74 |
| Case B observed run | 107,399 | 14,791 |
| Case J exact-head three-run cohort | 326 | 128 |
| Case I [case record] exact-head eight-run cohort | 1,709 | 810 |

The historical ledger distinguishes direct attempt-specific records from inherited reaggregation. Case B's 87 executed intervals have 14,785 union-busy seconds. Its envelope exceeds the union by six seconds, but that gap does not identify scheduler waiting. These rosters have different obligations, outcomes and subjects; they cannot be ranked as competing delivery strategies.

The research-date GitHub billing appraisal distinguishes per-job rounding, runner SKU, included allowance, public standard runner exemptions, larger runners and storage. For an illustrative meter that rounds each job upward to a minute, two jobs of 61 seconds each count as four metered minutes, whereas a single 122-second job counts as three. Both contain 122 recorded job-seconds. This constructed arithmetic does not establish that combining the jobs is lawful, changes actual cash, or matches any historical account contract.

The [Bouzenia and Pradel study](https://software-lab.org/publications/icse2024_workflows.pdf) examines 952 repositories and 1.3 million workflow runs during 2020–2023, estimating costs from job intervals and assumed pricing. Hardware, storage and some job classifications remain unknown. Its internal paid-tier run-count inconsistency is retained in the bibliography rather than silently resolved. The [GHALogs dataset](https://2025.msrconf.org/details/msr-2025-data-and-tool-showcase-track/1/GHALogs-Large-scale-dataset-of-GitHub-Actions-runs) provides another large log corpus, not complete account billing or labor evidence. Neither corpus was rerun in this composition.

## 3. Cost attribution is itself an evidence problem

The SQLite attribution experiment exercised 22 observations twice. A synthetic invoice line of 1,000 cents can be allocated 600 and 400 cents without changing the original total. Adding another unit is rejected. A separate negative credit of 200 cents remains a signed event, not an unsigned discount to be counted twice. Missing amounts cannot be allocated as known zero.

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

These 500 trajectories and 12,000 candidate-policy records are paired generated data, not independent production measurements. The raw results preserve unfinished-at-horizon work and blocked time separately. Do not call a policy cheaper merely because it has completed less work at the measurement cutoff.

## 5. Evidence reuse must earn its overhead

Chapter 3 established the validity conditions for reuse. Those conditions themselves require work: identify relevant inputs, compute keys, verify receipts, maintain discovery and establish current authority.

With common baseline cost S, detector costs c_i, evidence validation costs H_i, fixed discovery and maintenance M and invalidated indices I:

$$
C_\mathrm{repeat}=S+\sum_i c_i,\qquad
C_\mathrm{reuse}=S+M+\sum_i H_i+\sum_{i\in I}c_i.
$$

The reuse route is cheaper only if the cost of avoided detector executions exceeds its additional validation and maintenance costs. This comparison is conditional on equivalent mandatory assurance and legitimate admission.

The actual local detector experiment exercises compiled Python predicates and SHA-256 key computation against eight constructed cases. Each route pays the same initial qualification. Unknown dependency closure causes guarded full fallback; revoked authority prevents admission. Two process invocations produce identical decision rows.

| Route | Detector calls across 8 cases × 2 trials (one decision evaluation per case/trial) | Wrong decisions | Aggregate timing, first / repeat (ms) |
|---|---:|---:|---:|
| Full repeat | 90 | 0 | 29.323 / 29.833 |
| Guarded reuse | 68 | 0 | 291.661 / 314.882 |
| Naive reuse | 56 | 4 | 269.221 / 272.954 |

Across the sixteen retained decision rows per route, guarded reuse avoids 22 of 90 detector calls, about 24.44%, yet is much slower on these extremely cheap predicates. These counts exclude the separate 1,000 repeated evaluations per timing; the timing totals are not per-call durations. Naive reuse incorrectly admits shared-input and environment faults; its smaller call count is not an eligible savings comparison. Timing includes harness and validation work. An earlier process-per-detector attempt timed out twice; no complete result was obtained, and no startup-based speedup was inferred.

### From cheap predicates to expensive obligations

The [detailed technical companion](../reference/08-evidence-companion.md) preserves the complete sensitivity analysis, original tables, protocols and subsequent Stage A/B1–B9 observations. Read the following synthesis as a progression of questions, not a single pooled experiment.

First, can the cost ranking reverse as detector cost increases? The artificial hash-work sensitivity experiment measured 120 paired timings in two invocations. At zero extra rounds, guarded reuse was slower in both. At eight rounds, its aggregate timing advantage reversed between invocations; a retained-pair sensitivity calculation also reversed the first-run ranking. At 64 and 256 rounds, most selected pairs favored guarded reuse. This establishes a conditional crossover in the fixture, not a production threshold. The two early harnesses used different key representations, workloads and repetition counts, so their overhead ratios cannot be treated as estimates of one fixed cost.

Next, vary the mechanism and measurement boundary before selecting a policy:

| Evidence campaign | Decision-relevant result | Qualification boundary |
|---|---|---|
| [Stage A: factorial work](../reference/08-evidence-companion.md#expanded-scenario-experiment-interactions-not-a-single-crossover) | Across 4,320 paired timings, 117 scenario medians consistently favor reuse, 309 repetition and six reverse; topology and validation cost matter. | Constructed CPU work; incomplete key fails safety control. |
| [B1: actual compilation](../reference/08-evidence-companion.md#actual-compilation-and-native-verification-stage-b1) | Documentation-only changes have C guarded/full median ratios 0.514 and 0.508, but Python 1.171 and 1.126. | 160 paired timings total; controlled Linux tools and inputs, different contracts across tool families. |
| [B2: persistent receipts](../reference/08-evidence-companion.md#persistent-receipts-and-the-measurement-boundary-stage-b2) | Native C first-run internal ratio 0.245 becomes 0.903 when the process boundary is included. | 132 pairs; producer costs separate, local trusted store. |
| [B3: transport](../reference/08-evidence-companion.md#receipt-transport-and-validation-costs-stage-b3) | Python reuse slower in all 48 positive pairs; C favors reuse in 36 of 48. | 216 pairs; same-host TCP, public fixture key, no independent producer or WAN. |
| [B4: concurrency](../reference/08-evidence-companion.md#concurrent-candidate-verification-stage-b4) | In the native C mixed batch, first-run elapsed ratios move from 0.531 at one worker to 0.907 at six, even as CPU ratio stays near one-half. | 108 matched batches; fault-containing constructed workloads, no successful-delivery throughput claim. |

All comparisons here are guarded/full ratios (lower favors reuse for the named timing boundary). Stage A uses scenario-level medians; B1–B4 summarize specified paired observations within distinct scopes. These populations and denominators cannot be added or compared as a common success probability. The original timing ranges, failed and held cases, complete detector controls, separate producer costs and repeated observations remain in the companion and the custody index.

The practical insight is not simply that expensive checks should be cached. When the detector is cheap, validation can cost more than repetition even with no candidate execution. When changed inputs invalidate most obligations, little work remains avoidable. When the full route parallelizes well, avoided CPU need not translate into equivalent elapsed-time savings. A cheaper candidate-consumer measurement may also exclude the initial producer cost. A safe economic comparison must include the relevant boundary and expected volume, including invalid receipts and fallback.

### From controlled mechanisms to provider observations

A separate public-project investigation asked what actual returned workflow records establish, not whether reuse would improve those projects.

| External evidence | Observation | Decision limit |
|---|---|---|
| [B5: successful workflows](../reference/08-evidence-companion.md#observed-public-workflow-records-stage-b5) | Nine attempts, 75 jobs; five distinct project/head combinations. | No matched intervention, failures or retries. |
| [B6: adverse push sampling](../reference/08-evidence-companion.md#adverse-observations-and-sampling-limits-stage-b6) | Two of eighteen planned slots filled; 119 recorded failed-job seconds. | Empty strata do not establish absence of failures, cancellation or retries. |
| [B7: adverse PR histories](../reference/08-evidence-companion.md#adverse-pr-histories-and-evidence-quality-limits-stage-b7) | Fifteen attempts, 214 job records; four empty rosters and four negative intervals in three attempts. | Eight nonempty attempts have complete valid timing; no complete total across all attempts. |
| [B8: targeted retries](../reference/08-evidence-companion.md#retry-number-is-not-execution-multiplicity-stage-b8) | Six selected histories, twelve attempts, 46 job records; earlier rosters empty. | No observed repeated executed job meeting selection criteria; two histories overlap B7. |
| [B9: adjacent source revisions](../reference/08-evidence-companion.md#same-workflow-different-verification-subject-stage-b9) | Two changed leaves with 23 matching job names and identical workflow source. | Changed implementation can affect documentation; actual complete input closure and reuse permission remain unestablished. |

In one B5 release workflow, 18 job records sum to 32.60 minutes while the job envelope is 3.07 minutes; the observed overlap excess is 29.57 minutes. A separate single-job workflow has equal sum and envelope. This makes the accounting distinction concrete, but neither observation is a bill, critical path or measure of avoidable work. The original figure and complete nine-run comparison remain available.

In B8 the returned retry histories did not demonstrate repeated executed verification. In B9 a job called docs can consume implementation code, so matching names, workflow source and similar durations do not establish semantic redundancy. These are useful limits on a claim, not evidence that retry waste never occurs or reuse is never safe.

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

The exact dependence experiment enumerates 243 assumption cells across three dependence states. Forty-five have no common expected-loss optimum across dependence states; 125 have disjoint expected-loss and tail-optimum sets in at least one state. Thirteen cells have multiple minimax-regret winners, concealed in the earlier floating-point single-choice implementation. The corrected result retains ties instead of assigning an arbitrary winner. The numerical audit preserves the correction.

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

The [SEI economic architecture method](https://www.sei.cmu.edu/library/using-economic-considerations-to-choose-among-architecture-design-alternatives/) provides a decision-oriented framework, not universal weights. The [empirical microservices-migration study](https://doi.org/10.1007/s10664-023-10308-9) identifies systemic and technical work in this architectural transition through qualitative analysis of 19 interviews and 215 Stack Overflow discussions (abstract and methods). A [single-company microservices case](https://doi.org/10.1016/j.jss.2020.110710) reports an initial debt-proxy increase followed by slower growth. Neither supplies a transferable migration return.

The [technical-debt time study](https://research.chalmers.se/publication/511450/file/511450_Fulltext.pdf) reports 28.51% of selected task time attributed to debt in its replication, versus 23.1% of broader development time in the original. Those denominators differ and self-reported time is not a recovered cash cost. [Borg and colleagues](https://doi.org/10.1007/s10664-026-10889-1) report no significant later manual evolution-time or code-quality difference in a selected two-phase assistant study; absence of significance is not equivalence. Preserve this null alongside evidence of maintenance burden.

A sophisticated mechanism can justify itself at scale. The [SubmitQueue operational report](https://conf.researchr.org/details/icse-2025/icse-2025-software-engineering-in-practice/4/CI-at-Scale-Lean-Green-and-Fast) reports approximately 53% CI resource, 44% CPU and 37% P95 waiting reductions in three monorepos. Its before/after scope and abstract-level appraisal do not establish an invoice return or a benefit for a small independent repository. Compare the actual workload and incumbent before borrowing the architecture.

## 9. Respect the constraints that change the economic question

The comparative mechanism matrix connects these principles to product archetypes. A compiler may have expensive semantic evidence; a native package may need an actual installed target; a SaaS product may incur data reconciliation and incident loss; an independent project may have scarce owner attention. None has the same cost coefficients by default.

For applicable NASA projects, the [IV&V handbook](https://swehb.nasa.gov/spaces/SWEHBVD/pages/140640402/8.6%2B-%2BIV%2BV%2BSurveillance) describes technical, managerial and financial independence. A cheaper same-author review cannot discharge an applicable independent obligation. The [FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software) appraised in February 2026 concerns production and quality-management-system software in its specific medical-device context; it does not supply a universal product validation exemption. The [SEC Knight Capital settled order](https://www.sec.gov/Archives/edgar/data/1569391/000119312513401173/d613486dex101.htm) documents deployment and obsolete-code control deficiencies and possible preventive measures, not quantified counterfactual savings. These are retained source appraisals, not a fresh determination of binding regulatory applicability.

### Repeated jobs are not yet redundant jobs

The Case I [case record] returned cohort records eight runs and twelve jobs at one reported head. The push and PR standards jobs use the same workflow identity and named steps, with recorded durations of 122 and 113 seconds. Their pinned branch-policy source uses event-dependent ref selection and the workflow uses default checkout. Actual checked-out bytes and obligation and authority equivalence were not established; the PowerShell source was inspected but not executed. The 235 seconds cannot be declared avoidable duplication.

The Case F [case record] exact-head roster has four executed jobs totaling 78 seconds and a skipped publish record with a one-second inverted interval. The anomaly is preserved and excluded from executed interval summation. Earlier metadata and these later rosters describe overlapping populations, not additional costs. They do not prove publication, complete campaign cost or actual user success.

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

**Exercise 4. Evaluate guarded reuse.** Calculate the detector-call reduction from 90 to 68. Given measured timings, explain why fewer calls are not a savings claim, and why the naive route is ineligible.

**Exercise 5. Preserve quota feasibility.** Three windows have capacities [0,4,0]. A required action needs three indivisible units; two optional actions need two each. Compare required-first and optional-first. What if every window has only two units?

**Exercise 6. Price optional assurance.** In the constructed marginal model p=0.02, q=0.6, L=1,000 and combined incremental cost ten. Calculate expected gain. Repeat at p=0.005. What if the control is mandatory?

**Exercise 7. Compare loss objectives.** Compute expected loss and CVaR95 for the binary example (1% chance of 1,000 loss) and the fixed-cost-15 alternative. Why can preferences differ legitimately?

**Exercise 8. Challenge duplicated activity.** Two events execute the same workflow and named steps at one reported head. What evidence would establish that retiring one preserves the necessary proposition? Explain why the observed 235 seconds is not established savings.

**Exercise 9. Evaluate migration.** A replacement costs 80 units initially, saves 30 per year and requires 20 units of transition overlap in year one. Compute incremental net at years two and four, ignoring discount and residual value. Identify three conditions that could make it ineligible or reverse the ranking.

**Exercise 10. Decide whether to investigate further.** An optional scheduling mechanism has a favorable model result but no measured maintenance, actual equivalent-assurance comparator or portfolio capacity evidence. Design a minimal evidence acquisition that could change the decision. Explain what remains a hold.

[Worked solutions and feedback](../practice/08-economics-solutions.md)

## Engineering takeaway

Economics begins with comparable eligible outcomes and trustworthy accounting. Avoidable execution is only one component of lifecycle cost. Shared capacity, stale evidence, additional assurance, maintenance, transition and operational consequences may change the decision. Compare the burdens and intended outcomes of mechanisms satisfying the actual obligations; choose a justified alternative only when the evidence and uncertainty support the ranking, and otherwise retain an adequate incumbent or investigate further. Do not mistake the cheapest incomplete route for an improvement.

Chapter 9 investigates the procedural and authority constraints that determine whether an alternative is eligible in the first place.

[Chapter 9: Procedural efficacy and governance](09-procedural-efficacy.md) · Full research · [Chapter 7](07-product-quality.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 08 v0.4.1 · Formal model · Historical ledger · Mechanism matrix · Claim register · Bibliography · Experiment protocol · Adversarial review · Author closure · Independent handoff.

The bounded research supports six conditional propositions and meaningful adverse controls. Actual matched native/production process economics, invoices, active labor, actual agent usage, independent acceptance and delivered outcomes remain open. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 8](../practice/harbor-dispatch-case.md[case record]-portfolio-economics-compare-eligible-outcomes) before reading its [worked decision](../practice/harbor-dispatch-solutions.md[case record]-portfolio-economics). [Laboratory 1](../practice/labs/assurance.md) explores the conditional reuse crossover; [Laboratory 2](../practice/labs/cadence.md) examines batching and queue capacity. Both use separate constructed fixtures, not additional empirical observations.
