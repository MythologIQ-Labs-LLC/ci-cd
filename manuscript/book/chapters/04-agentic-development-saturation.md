# Chapter 4: Agentic Development Saturation
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** measure unique qualified scope rather than candidate activity; identify capacity constraints and accumulated unfinished demand; evaluate concurrency, coordination and speculative work; allocate verification effort without weakening mandatory assurance; and recognize when short-term acceleration creates longer-term maintenance burdens.

The first three chapters established what evidence contributes, when it should be acquired and when it becomes inapplicable. We now use those principles to examine a delivery system whose rate of candidate generation can change substantially. This chapter develops the retained Chapter 04 research, including its favorable, adverse and null comparisons.

## 1. A faster author cannot remove every delivery constraint

In Case F PR [case record], an accounting-reconciliation workflow was cancelled before it produced the required receipt. The successor changed the reconciliation engine, its test and the workflow, but not the package source. The cancelled and corrected provider record envelopes were 498 and 37 seconds respectively. A separate historical report gives 2.952 seconds for the corrected reconciliation operation.

The exact source comparison establishes that the correction addressed a different part of the system from package implementation. The earlier attempt is right-censored; its successful completion time is unknown. The recorded envelopes are not active runner occupancy, and their ratio is not a controlled speedup estimate. Later review, exact-head gates, merge and reported public-byte readback remain distinct events.

The significance is straightforward. Additional authoring capacity cannot, by itself, correct a defective reconciliation mechanism. Nor can it decide which release has legitimate priority or make a required external dependency available.

Other constraints appear in Case G PR [case record], where a reviewed and corrected candidate remained a draft under an explicit priority and authority hold, and Case A PR [case record], where proof, SDK and dependency-check requirements constrained progress at the recorded checkpoint. These historical cases are not measurements of the causal effect of agent concurrency. They show why an investigation must distinguish candidate generation, verification, integration and authorized admission.

The problem is not unique to AI agents. Agentic engineering makes the question particularly important because candidate generation can be increased without proportionally increasing every resource that the resulting work consumes.

## 2. Count the work that matters

A useful measurement begins with a stable identity for accepted scope. An item is a predeclared unit of work with acceptance obligations and any necessary prerequisites. It need not be a ticket or a pull request. Those are representations of work, not necessarily equivalent units.

An attempt is an implementation effort for an item. Several attempts may target the same item; one pull request can consolidate several items; a later candidate may supersede an earlier candidate. None of these relationships should silently increase the number of unique delivered items.

| Endpoint | Count or record | Do not substitute |
|---|---|---|
| ADM: development | Implemented candidate with applicable implementation evidence | Token count, generated lines or repeated attempts |
| ADLM: delivery | Unique qualified and legitimately admitted scope | Every green check, merged PR or closed issue |
| Verified deployment | Authorized placement at the intended target with applicable operational verification | Package creation, merge or rollout attempt alone |
| Realized value | Observed outcome against an intended objective and relevant comparator | Deployment count or assumed business benefit |

These are the book's measurement boundaries, not a mandatory release topology. A repository may combine qualification and merge in one authorized transition, but the evidence must establish that fact.

~~~mermaid
flowchart LR
  D[Accepted demand] --> G[Candidate generation]
  G --> R[Review]
  R --> Q[Qualification]
  Q --> I[Integration and authority]
  I --> A[Admitted scope]
  A --> P[Authorized rollout]
  P --> V[Observed outcome]
  R -->|Repair| G
  Q -->|Fault or missing evidence| G
  I -->|Stale or conflict| G
  I -->|Authority hold| H[Blocked work]
  H --> I
~~~

*Conceptual delivery flow, adapted from the research. Shared resources, dependencies and blocked work are not represented by a single linear clock.*

A useful ledger retains item and attempt IDs, readiness and transition times, subject identity, applicable obligations, resource occupation, waits, rework, supersession, abandonment and outcomes. Only the transitions relevant to the decision need elaborate instrumentation. Avoid collecting a comprehensive process dashboard when a focused bottleneck investigation is sufficient.

### A historical example of duplicate accounting

The historical ledger records that Case F [case record] closed without merging independently, but its exact head was a direct parent of the consolidated Case F record candidate and an ancestor of the final merged head. Counting both independently as delivered changes would require a semantic scope reconciliation. Ancestry alone does not prove that every intended behavior of the earlier contribution survived.

The recorded Case A Case A record, Case A record and [case record] heads diverged. Neither overlapping intent nor a desire to close redundant work proves that their scopes were integrated. Closure and delivery are separate propositions.

## 3. Understand saturation before choosing a concurrency limit

Let A(t) be cumulative unique arrivals into an explicitly defined system, D(t) cumulative admitted scope, X(t) terminal abandoned scope, and W(t) unfinished inventory at time t. Conservation gives:

$$
W(t)=W(0)+A(t)-D(t)-X(t).
$$

If a team introduces eight comparable items per day and admits four, with no abandonment, unfinished inventory grows by four per day. After five days it has increased by twenty. Repeated implementation attempts do not create new accepted scope and need a separate ledger. Work that is not yet admitted into active development may still be waiting in the wider demand system.

A simple active work-in-progress (WIP) limit can reduce the amount of simultaneous work without eliminating the backlog. That may help coordination, attention and recovery, but the entire residence of the item matters when claiming improved delivery.

Under stable long-run conditions and consistent populations, [Little's relation](https://doi.org/10.1287/opre.9.3.383) connects mean inventory L, throughput lambda and mean residence T:

$$
L=\lambda E[T].
$$

For a finite campaign, use the actual occupancy integral, including the residence accumulated by unfinished work. Do not apply a stationary formula to a growing queue or estimate total residence using completed items only.

### Capacity is a necessary bound, not a promised output

For stage j, let m_j be effective service capacity in slots, and d_j mean slot-time demand per unique admitted item, including expected retries and coordination. In a simplified stable homogeneous system:

$$
\frac{Q}{T}\le \min\left(\lambda_\mathrm{demand},\ \min_j\frac{m_j}{d_j}\right).
$$

The ratio has units of items per time. Actual throughput can be lower because of precedence, blocking, shared resource contention and changing subjects. A shared resource with capacity C_r and per-item demand w_r supplies another bound C_r/w_r. The longest required dependency chain and total resource work divided by capacity also bound completion time.

Consider a newly constructed exercise in a consistent daily unit. Generation can produce twelve items, review can serve six, qualification eight and authority/admission ten. Demand is at least twelve. The upper bound on qualified throughput is six items per day. Adding generation capacity from twelve to twenty does not change that bound. Raising review capacity to nine raises the bound to eight, at which point qualification constrains it. Neither improvement is an observed production throughput increase.

Some work cannot run concurrently because a required predecessor has not established its output. Removing that ordering without equivalent evidence is not acceleration at equal assurance. Conversely, coarse locks can serialize genuinely independent tasks and unnecessarily reduce capacity.

### Variability and retry demand

Mean service demand is not the whole story. A stationary single-server heavy-traffic approximation associated with [Kingman](https://doi.org/10.1017/S0305004100036094) gives:

$$
E[W_q]\approx \frac{c_a^2+c_s^2}{2}\frac{\rho}{1-\rho}E[S].
$$

Here the squared coefficients of variation describe arrival and service variability, rho is utilization below one and E[S] mean service time. If both squared coefficients are one and mean service is ten minutes, the approximation gives forty minutes of waiting at utilization 0.8 and ninety minutes at 0.9. This is an illustrative single-server calculation, not a prediction for a human review team or a multi-stage CI system. Bursty demand, nonstationary staffing and coupled stages can change the result.

Retries also consume service. Under the deliberately restrictive assumption that each attempt independently fails with probability p, expected attempts with at most K attempts are:

$$
E[N_K]=\sum_{i=0}^{K-1}p^i,\qquad P(\text{success within }K)=1-p^K.
$$

With p=0.25 and K=3, expected attempts are 1.3125 and modeled eventual success is 0.984375. These are probabilities in a stipulated model. If failures are due to a persistent missing dependency or refused authority, another attempt is not an independent opportunity for success. The correct response may be diagnosis or hold, not increasing the retry budget.

## 4. What studies of AI-assisted development establish

The appraised research bibliography contains different endpoints, populations and periods. The apparent contradictions are useful precisely because they discourage a universal productivity coefficient.

| Study | Reported result | Interpretation boundary |
|---|---|---|
| [METR 2025 randomized task study](https://arxiv.org/html/2507.09089v1) | 16 experienced OSS developers, 246 tasks; 19% longer with AI permitted, interval +2% to +39% | Familiar mature repositories and early-2025 tools; task effort, not delivery throughput |
| [Cui et al. field experiments](https://doi.org/10.1287/mnsc.2025.00535) | 4,867 developers; pooled +26.08% completed-task proxy, SE 10.3 percentage points | IV/complier estimate using weekly completed PRs, 2022–23 code completion; not native delivery |
| [METR 2026 follow-up](https://metr.org/blog/2026-02-24-uplift-update/) | Authors suggest likely acceleration in newer conditions | Task and participant selection weaken the newer estimate |
| [Agent PR rejection study](https://arxiv.org/html/2605.22534v1) | Among 353 sampled rejections, 126 agent failures, 110 non-agentic, 117 unknown | Stratified sample; not population failure rates; process and technical causes differ |
| [ESEM adoption study](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67) | Four of eleven metrics retain significance in Table 5; six of ten initially significant metrics lose it (the prose reports seven of ten) | Observational assignment and concurrent changes limit attribution |

Other work appraised in the original research, and not individually cited in this edition, reports selection into less central code as an explanation for apparent review and quality associations in pre-agentic autocomplete, and increasing merged-PR activity in growing AI infrastructure repositories. Neither design isolates a causal agent-count effect. Merged-only data excludes the rejected and unfinished population. The earlier source appraisal describes access depth and raw-data gaps. For the adoption study, Table 5 (p. 67:10) shows ten significant within-subject metrics at the adjusted 0.05 threshold, of which four retain significance in the comparison. PR size is nonsignificant in both analyses. The prose on p. 67:5 instead reports seven of ten losing significance. We do not infer the authors' intended count or treat either count as a calibrated misattribution rate.

Parallel-agent experiments likewise address different problems. The [CooperBench preprint (v1, January 2026)](https://arxiv.org/html/2601.13295v1) reports lower success for cooperation than for one agent implementing both features, summarizing the difference as “30% lower success rates” in its abstract. That headline is retained as the authors' description, not converted into a percentage-point gap or an independently calculated relative effect. Communication reduces some textual conflicts but does not establish joint success. [The ESEM 2026 structured coordination study](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.18) instead studies multiple agents pursuing one issue in a shared workspace. It reports a positive resolution difference with structured coordination; the silent two-agent comparator is equivalent to single within the ±5 percentage-point equivalence margin stated in its methods (§4.6; §5.2 reports the test result). The coordinated route costs more per resolved benchmark task than single on both evaluated models, but less than silent parallelism, using provider list prices.

The [ParallelPilot interface study](https://www.microsoft.com/en-us/research/publication/parallelpilot-supporting-coordination-and-monitoring-in-parallel-ai-coding/) reports increased short-task ticket throughput under supervised concurrency; its abstract-level appraisal does not establish equivalent native assurance or isolate agent count. These results can coexist because independent tasks, coupled features and competing attempts at one issue impose different coordination and evidence costs.

Before applying a reported uplift, ask what was randomized or observed, which population was included, what endpoint was measured, and what happened to unsuccessful work. A faster candidate is a useful intermediate outcome, not a completed delivery.

## 5. Compare policies in the conditions where they matter

The first saturation experiment modeled 48 offered items, 180 ticks, eight seeds, 64 factorial bundles and five controls. Eight scheduling alternatives produced 4,416 constructed outcomes. All use the same planted-fault reference, review and qualification requirements and paired attempt draws, with three attempts maximum. The reference is perfect only for its designed faults.

| Constructed condition | Selected results | Lesson |
|---|---|---|
| Independent work, spare capacity | Serial admits 30; cap4 and uncapped 48 | More development capacity can help |
| Saturated review | Cap4 and uncapped generate 48, admit 17; staged generates 25, admits 17 | Fewer active attempts need not reduce whole-system waiting |
| Saturated owner decision | Same three alternatives admit 17 | Review is not the only downstream service |
| Sparse arrivals | All policies admit 30, with 18 offered items not yet arrived | Demand can limit output |
| Coupled expensive work | Uncapped averages 72.75 attempts and 1 admission; serial 6.125 attempts and 3.625 admissions | Additional attempts can amplify invalidation |

In the review-saturated control, staging reduces peak active WIP from 48 to 8, yet the total system residence area is 7,161 for all three alternatives. Work has been moved from active WIP into backlog. This is a strong counterexample to the claim that reducing visible WIP necessarily removes waiting.

Under the experiment's arbitrary cost weights, staged review-saturated operation costs 843 virtual units versus 866 for cap4 with the same 17 admissions. That is a constructed benefit on one measure, not proof of lower actual cost or earlier delivery.

The initial favorable risk-aware strategy prioritizes weighted items and locks the exact domains responsible for modeled stale epochs. Its advantage is partly aligned with the model's design. The second perturbation experiment, 1,632 outcomes, therefore tests priority and locks separately, adds cross-domain dependencies and varies overhead.

In the independent base control, FIFO admits 35.875 mean items, coarse locking alone 9.5, and combined priority/locking eight, despite no stale faults. In the coupled control, locking improves mean admissions from 27.5 to 33.375 and reduces stale failures from 29.5 to 14.25, but does not eliminate cross-domain conflicts. Under adverse combined overhead, FIFO admits 11.25 and the combined policy 2.75.

A useful coordination mechanism can be harmful outside its appropriate domain. The lesson is to distinguish real interference from artificial serialization, and test the cost of the control itself.

### A constructed queue: when faster arrival stops producing useful output

The campaigns above model whole delivery systems. A separate, much smaller constructed experiment isolates one question: when work arrives faster than it can be served, does more arrival produce more useful output, or only a longer queue? It also asks what bounded admission, cancellation and per-tenant fairness change. It is not part of the six campaigns counted at the end of this chapter, and it is not historical evidence. The plan, ten hand-derived result cells and the event roster used below were registered on [issue #12](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/12) before any code was written; the result receipt is on the same issue.

Time is virtual minutes. Every request needs 10 worker-minutes of service. A delivered request is *useful* if it completes within 30 minutes of arriving and *late* otherwise; a request that was withdrawn but served anyway is *wasted*. The 30-minute deadline is a modeling choice that stands in for "still worth having", not a measured service objective. Four policies are compared:

- **Unbounded intake** admits everything, serves first in, first out, and honors withdrawal: a queued request is removed, and a request in service is cancelled, its worker freed and the minutes already spent charged.
- **Unbounded, no cancellation** admits everything and serves withdrawn requests anyway.
- **Bounded** admits a request only while fewer than two requests per worker are admitted and unfinished, and otherwise rejects it at once (fails closed). It honors withdrawal.
- **Fair** is unbounded intake with round-robin dispatch: a free worker serves the next tenant, in cyclic order after the last tenant served, that has queued work. With a single tenant it behaves exactly like unbounded intake, and its rows are identical.

Nine constructed workloads run under every policy with one and with two workers, giving 72 result rows. Each row must account for every offered request exactly once: offered = rejected + withdrawn while queued + cancelled in service + useful + late + wasted. All 72 rows reconcile. Comparisons below use useful delivered requests and service minutes, not admitted or offered counts.

The "accelerated coding" case is a rate sweep at fixed capacity. The base rate is one request every 20 virtual minutes over the first 120 minutes, which is half of one worker's capacity. At 2× the arrival rate equals one worker's capacity exactly; at 4× it is twice that capacity. A fourth workload has the same mean rate as the 2× sweep but arrives in three bursts of four, at minutes 0, 40 and 80.

![Constructed admission queue with one worker: useful, late and rejected requests under unbounded and bounded intake for the steady 1x, 2x and 4x rate sweep and the bursty workload](../../figures/04-admission-queues.svg)

| One worker | Offered | Unbounded: useful / late | Unbounded service minutes | Bounded: useful / rejected | Bounded service minutes |
|---|---:|---:|---:|---:|---:|
| Steady, 1× | 6 | 6 / 0 | 60 | 6 / 0 | 60 |
| Steady, 2× | 12 | 12 / 0 | 120 | 12 / 0 | 120 |
| Steady, 4× | 24 | 5 / 19 | 240 | 13 / 11 | 130 |
| Bursty, mean 2× | 12 | 9 / 3 | 120 | 6 / 6 | 60 |
| One burst of six at minute 0 | 6 | 3 / 3 | 60 | 2 / 4 | 20 |
| Steady overload, one every 5 minutes for 60 minutes | 12 | 5 / 7 | 120 | 7 / 5 | 70 |

Up to capacity, faster arrival raised useful output in proportion: 6 at 1×, 12 at 2×. Beyond capacity it did not merely stop helping. With unbounded first-in-first-out intake at 4×, the queue grew until almost every request waited past its deadline: 5 useful and 19 late, for all 240 minutes of service. The bound kept the queue short and delivered 13 useful requests for 130 minutes, but it did so by refusing 11. Those 11 are not delivered; they are unfinished demand returned to whoever offered it, which is the conservation identity of section 3 with the rejected work moved outside the system boundary rather than removed.

The bound is not a general improvement. Under light load it changed nothing, the registered null result: at 1× both policies delivered the same 6 useful requests. Under bursts it was the worse choice. With the same mean rate as the 2× sweep, bursty arrival cost unbounded intake 3 useful requests against steady arrival (9 against 12), and the bound cut useful output further, to 6, by rejecting half of each burst. In a single burst of six it delivered 2 useful requests against unbounded intake's 3. A bound sized for sustained overload discards work that a short queue would have absorbed. A stable-rate model, which sees only the mean, would show neither the cost of the bursts nor this reversal.

Capacity changed the picture more than policy did. With two workers, every policy delivered all 24 requests at 4× and all 12 bursty requests as useful, and the bound rejected nothing in either. The bound still rejected work in the single burst of six (4 useful against 6) and in the two-tenant workload below (4 useful against 6), so with two workers it never delivered more useful requests than unbounded intake in this roster.

Cancellation saves service, not output, in this fixture. Six requests arrive together and three are withdrawn at minute 15, one of them while in service. With one worker, honoring withdrawal and not honoring it both delivered 2 useful and 1 late request. Honoring it used 35 service minutes, including the 5 minutes charged to the cancelled request; serving the withdrawn requests anyway used 60 and produced 3 wasted results. With two workers the totals were 4 useful either way, for 45 against 60 service minutes.

Fairness moves delay between tenants; it does not create output. Tenant A offers six requests at minute 0 and tenant B two at minute 1. With one worker, first-in-first-out service gave B a mean arrival-to-completion time of 74 minutes and A 35; round-robin dispatch gave B 29 and A 50. Both policies delivered 3 useful requests. With two workers the round-robin policy changed B from 39 to 24 minutes and A from 20 to 25, with 6 useful requests either way. The bound, which counts admitted work globally rather than per tenant, rejected both of B's requests with one worker and with two. The results record B's latency under the bound as absent, not zero: a tenant that is excluded has not been served quickly.

The fairness result rests on stated assumptions. Tenants are trusted labels with equal weight and equal service demand; there are no priorities, quotas or per-tenant bounds; fairness acts only on which queued request a free worker takes, not on admission; and only one two-tenant workload was run. A bounded policy with per-tenant shares was not tested, so nothing here says how a fair bound would behave.

### A constructed durable admission journal

Admission decisions must survive the admitting process. The same experiment includes a small file-backed admission store. Each decision is appended to a journal as one line of JSON carrying a sequence number and a CRC-32 checksum, and written to disk with `fsync` before the call returns. The store enforces a capacity of two active requests, admits each idempotency key at most once ever (a completed or cancelled key is not re-admitted), and records cancellation and completion as journal records. On opening, it rebuilds its state only from the journal. A torn or failed-checksum *final* record is discarded and the file truncated to the last good record; a bad record anywhere else makes the store refuse to open.

The registered fifteen-step roster drives it:

| Step | Event | Outcome |
|---:|---|---|
| 1–2 | Admit `a`, then admit `a` again | Admitted; then reported as a duplicate of the same admission |
| 3–4 | Admit `b`, then `c` | `b` admitted; `c` rejected at capacity |
| 5 | Reopen the store from disk, admit `c` | Rejected: capacity state recovered from the journal |
| 6–7 | Cancel `a`, admit `c` | Cancelled; `c` admitted |
| 8–9 | Complete `b`, admit `b` | Completed; reported as a duplicate, not re-admitted |
| 10 | A separate process writes half of an admission record for `d` and exits with status 137; the store is reopened | Torn record discarded; `d` not admitted; active set `{c}` |
| 11–13 | Admit `d`, cancel `b`, cancel unknown `z` | Admitted; `already-completed`; `unknown` |
| 14 | Reopen and read the journal | Six records, one admission per key, active set `{c, d}` |
| 15 | Damage the second record, reopen | Open refused |

Restart and cancellation are executed, not described. Every reopen constructs a new store that has only the file to go on. The crash in step 10 is a real child process that exits mid-write without cleanup. Cancellation in the store appends a real record, and cancellation in the queue frees the worker in the simulation. The tests that check this are `Durable.test_registered_event_roster` (the whole roster above), `Oracle.test_hand_derived_cells` (including the two withdrawal cells), `PlantedDefects.test_queue_defects_are_caught` (a cancellation that frees the request but keeps the worker busy must change the result) and `PlantedDefects.test_store_defects_are_caught`. The last of these requires three planted store defects to change the roster: ignoring idempotency keys, keeping a torn final record, and opening past a corrupt middle record. Keeping the torn record silently lost the admitted request `d` after restart. `Guards.test_failed_checksum_on_a_complete_final_record_is_discarded` covers a complete final record whose checksum fails. Four planted queue defects (a bound that admits at the limit, the cancellation that keeps its worker, a first-in-first-out pick that skips the head, and accounting that drops withdrawals) are also caught.

What the journal does not establish is as important. It has one writer and no locking, so it says nothing about concurrent admitters. The crash is injected at one point, half-way through an admission record; crashes during truncation or during a cancel or complete record were not injected, and power loss was not tested, so durability rests on the filesystem honoring `fsync`. CRC-32 detects accidental damage, not deliberate tampering. A corrupt middle record stops the store, and recovery from that state is left to an operator. The queue simulation and the store are separate: the store is not driven by the simulated workloads.

### What the queue experiment does and does not establish

It shows, for constructed requests with a fixed service time and a single deadline, that useful output can fall when arrival passes capacity under unbounded first-in-first-out intake, that a fail-closed bound can recover useful output under sustained overload by refusing work, and that the same bound loses useful output under bursts. It shows cancellation saving service and fairness redistributing delay, both without changing useful output in this roster.

It does not establish any of those effects for real work. Service time never varies, so variability enters only through arrivals; the stationary approximation in section 3 suggests that service variability would lengthen waits further, but this fixture does not test it. Rejected requests never return, whereas real rejected work is often retried and becomes retry demand. Withdrawal is scheduled in advance and cancellation is instantaneous and free. The bound of two per worker was fixed in the registration, not tuned. All quantities are virtual minutes and constructed requests: not measured runtime, not billing and not a production frequency. One author wrote the fixture, the policies, the oracle cells and the predictions, so agreement shows that the implementation does what was registered; the independent elements are the hand-derived cells and the planted defects that the tests require to fail.

The historical cases at the start of this chapter show constraints that this model cannot represent: a defective reconciliation mechanism, an explicit priority and authority hold, and external proof and dependency requirements. The queue has only capacity and arrival. It complements those cases, and the staged-dispatch result in this section, by showing one mechanism in isolation: past capacity, additional arrivals can turn into lateness or rejection rather than delivered scope.

To reproduce from the repository root with Python 3 and only the standard library:

```sh
python proofs/admission_queues.py > /tmp/admission-queues.json
cmp /tmp/admission-queues.json proofs/results/admission-queues.json
python -m unittest discover -s proofs -p test_admission_queues.py
python -O -m unittest discover -s proofs -p test_admission_queues.py
python manuscript/figures/build_experiment_figures.py --check
```

The output was reproduced byte for byte on 14 December 2026 with CPython 3.13 on Linux, in normal and `-O` modes, and all fourteen tests passed in both modes. The [experiment](../../../proofs/admission_queues.py), its [tests](../../../proofs/test_admission_queues.py), the [raw results](../../../proofs/results/admission-queues.json) (every row, including the null and unfavorable ones), the [figure module](../../figures/fig_04_admission_queues.py) and an [inactive workflow template](../../../workflows/30-admission-queues.yml) are retained with the reference collection. The [catalog qualification record](../../../docs/catalog-qualification.md) holds one hosted run of the template's exact bytes, with an added `pull_request` trigger, that concluded successfully on 14 December 2026. That run shows that the fixture executes on a hosted runner, nothing about the performance of a real admission service.

The template runs this fixture with read-only repository permissions and a pinned checkout action. It does not admit anything. Before adapting it, an adopter must replace the fixture with tests of their own admission service; establish that service's storage durability and concurrency control between writers; measure real service times and decide what a deadline means for their work; decide where rejected and withdrawn work goes and how retries are limited; set per-tenant shares if tenants compete; verify the pinned action revision; and decide whether the job should become a required check, which the template alone does not make it.

## 6. Speculative attempts and independent verification

A delayed hedge starts another attempt when an original attempt takes unusually long and spare capacity is available. An eager race starts competing attempts immediately. In either case, only one winning admission can count for a unique item.

In an ideal race with independent identically distributed completion times and survival function S(t), the minimum completion time has survival S(t)^2. With simultaneous start and instantaneous cancellation, expected combined occupied service time is twice the integral of S(t)^2. Real races share resources, may cancel late and may produce different or defective outputs. A fast passing candidate is not necessarily a correct one.

The third experiment evaluates single attempts, eager replication, delayed hedging and late cancellation over 1,088 outcomes. It separates gate admission from latent planted correctness and retains imperfect-gate and perfect-gate strata. In the constrained clean control, single generates 32 and admits 28; eager generates 64 and admits 22.75 mean, and late cancellation admits 17.75. In the spare long-tail control, delayed hedging improves admission from 26.25 to 27.5 with virtual cost increasing from 814.375 to 873.625. Under imperfect gates, eager and late-cancel policies each have two scenario means where gate admissions rise without correct admissions rising.

The evaluation oracle knows the planted truth; the admission mechanism does not. These cases do not establish actual escape probabilities. They illustrate why measuring only the first passing candidate can reward a mechanism that generates more opportunities for false admission.

### Another reviewer is not automatically another independent detector

Let q_1 and q_2 be conditional miss probabilities for a relevant fault. Without an independence assumption, the joint miss is bounded by:

$$
\max(0,q_1+q_2-1)\le P(M_1\cap M_2)\le\min(q_1,q_2).
$$

Two reviewers with miss probabilities 0.2 each may jointly miss anywhere from zero to 0.2; independence would yield 0.04. In a constructed common-blind-spot mixture with probability c and otherwise independent residual misses r_1 and r_2, the joint miss is c+(1−c)r_1r_2. Sharing a wrong requirement or test oracle can impose a floor that further similar reviews cannot remove.

The historical [Knight and Leveson study](https://doi.org/10.1109/TSE.1986.6312924) challenges assumed independence of independently prepared software implementations. It is not an LLM reliability estimate. Contemporary findings appraised for this work, including the studies cited below, similarly distinguish model family, fresh context, capability and actual adjudication. The [cross-model review study](https://arxiv.org/html/2607.21656v1) reports benefits for one writer/reviewer direction and losses for another; some reviews introduce regressions. [Song's planted-error study](https://arxiv.org/abs/2610.01471) and [Stephens' historical replay](https://stephens.page/blog/fresh-eyes-beat-a-second-family/paper/) do not establish a general family-diversity advantage. A [small hidden-test review study](https://arxiv.org/abs/2611.10098) reports no pass/fail transitions in forty completed workflows of forty-eight planned. Preserve incomplete attempts and the study's limited power.

Independent evidence and an independent reviewing principal are related but distinct. A fresh session may improve reasoning without creating a separate authoritative reviewer; different reviewers may share the same inadequate oracle.

## 7. Adaptive dispatch is itself an intervention

A fixed active WIP ceiling is a dispatch constraint, not necessarily a physical worker limit. A controller may observe downstream queues and adjust that ceiling. Its observations can arrive late, be noisy or missing, and the changes themselves can consume resources.

The fourth experiment compared five fixed ceilings with three adaptive policies using paired stage schedules and the same constructed assurance requirements. It produced 3,168 outcomes. Against fixed8, across 64 factorial scenario means:

| Adaptive mechanism | Higher / equal / lower admitted count | Mean virtual cost difference |
|---|---:|---:|
| Reactive queue | 0 / 7 / 57 | −288.896 |
| Smoothed queue | 0 / 13 / 51 | −86.799 |
| Capacity estimate | 4 / 20 / 40 | +140.107 |

No adaptive controller dominates fixed8 on both count and total virtual cost in a factorial mean. The capacity estimate beats the best tested fixed count in three cells, but has higher pooled cost per admitted item than fixed8 in all 64 cells. Lower total cost of a restrictive policy can reflect incomplete work rather than greater efficiency. One capacity-estimate benefit reverses under a sixteen-tick measurement lag. Other delay effects are not monotonic.

Service overload research, including [Welsh and Culler](https://www.usenix.org/legacy/publications/library/proceedings/usits03/tech/full_papers/welsh/welsh_html/usits.html) and [Breakwater](https://www.usenix.org/conference/osdi20/presentation/cho), motivates downstream feedback and admission credits. Its service request assumptions are not a license to discard engineering demand or weaken evidence requirements.

A stylized proportional controller illustrates why delay matters. Let e_t be queue deviation from a target and k the correction gain. With constant service and no saturation or noise:

$$
e_{t+1}=e_t-ke_{t-d}.
$$

For zero delay, the error multiplier is 1−k; convergence requires 0<k<2. With one-step delay the characteristic polynomial is z²−z+k, and both roots are inside the unit circle only for 0<k<1. This is a local analytical illustration, not a stability proof of the simulated policies or any actual engineering controller.

Begin with an understandable fixed baseline. Add feedback only when observations and intervention cost justify it. Test missed signals, oscillation, abrupt workload changes, safe draining and failure recovery. Do not optimize the apparent queue by excluding held or unarrived work.

## 8. Where should the next unit of capacity go?

Suppose generation and review are the only limiting stages, with capacities m_g and m_r, service demands d_g and d_r, and a transfer x of genuinely substitutable generation capacity to review at conversion alpha. The equalizing transfer for the simplified bound is:

$$
x^*=\frac{d_r m_g-d_g m_r}{d_r+\alpha d_g}.
$$

Clip the result to the feasible interval; qualification, authority or demand may constrain the system earlier. If both demands are one slot-day per item, m_g=12, m_r=6 and alpha=1, a transfer of three produces nine slots at each stage. If qualification can serve only eight, the overall bound is eight and can already be reached with a transfer of two. These are constructed capacities. The equation does not authorize treating an available agent as an eligible independent reviewer or a human decision maker.

The fifth experiment tests five allocations of a finite virtual budget: generation, same-profile review, complementary-profile review, reusable evidence and risk-targeted review. The mandatory gate remains fixed, but supplemental detector capability differs by design, so actual assurance is not equal across treatments. Findings can be false, adjudication can fail and repairs can introduce defects. Changed candidates must requalify.

Across 64 factorial cell means:

| Allocation vs generation | Correct count higher/equal/lower | Absolute escapes lower/equal/higher |
|---|---:|---:|
| Same profile | 20/4/40 | 52/4/8 |
| Diverse profile | 26/0/38 | 60/0/4 |
| Reusable evidence | 32/0/32 | 64/0/0 |
| Risk-targeted | 32/0/32 | 64/0/0 |

Lower absolute escape count can result partly from processing fewer items. Reusable evidence still has a higher pooled escape share among admitted items in two cells, and targeted review in four. A high-budget shared-fault case shows increased correct count and decreased escape count with additional virtual cost; a low-budget case loses correct count while reducing escapes. None of these 1,980 constructed outcomes establishes real detector rates or optimal spending.

A marginal model clarifies why reviewing already-correct work can be harmful. For baseline-passing candidates, let p be residual fault prevalence, t additional conditional detection, f false-alarm probability, a and b adjudication acceptance of true and false findings, s repair success and g regression probability after an accepted false finding. Before requalification, a simplified expected fault reduction is:

$$
\Delta F=ptas-(1-p)fbg.
$$

For a constructed case with p=0.1, t=0.6, a=0.8, s=0.75, f=0.1, b=0.5 and g=0.4, expected reduction is 0.036−0.018=0.018 per candidate. At p=0.01, it becomes 0.0036−0.0198=−0.0162. The example is not a calibration of reviewers. It demonstrates the dependence of marginal review value on residual prevalence, valid findings, successful adjudication and regression risk. A changed revision still requires applicable requalification.

Actual reviewer studies also expose imperfect evaluation labels and overcorrection. The [revised December effort preprint](https://arxiv.org/abs/2611.33639v2), consulted via a [PDF mirror](https://zga-arxiv.unionpdf.com/pdf/2611.33639), reports reduced false success with higher effort across the studied Claude models, but higher effort is not universally superior and no evaluated configuration establishes a reliable gate. The revised evaluation uses corrected labels; the earlier version and revision must not be pooled. Label uncertainty and cost tradeoffs remain. The linked [overcorrection replication](https://arxiv.org/abs/2611.39209) identifies an omitted assertion invocation in an earlier label-checking script. These findings reinforce Chapter 1's oracle lesson: better evaluation requires evidence for the expected result, not merely a more expensive judge.

## 9. Sustainability: the next task inherits today's result

An admitted candidate becomes part of the conditions in which future work takes place. Distinguish pending integration from inherited behavioral failures, maintainability liabilities and missing knowledge. Static complexity and issue count are not monetary debt measures.

[SWE-Maintain](https://arxiv.org/abs/2610.14768) reports a −5.6 percentage point current-task resolution difference across 1,996 paired later events on agent versus developer histories, with a −14 point difference when earlier tests must also pass. In a selected subset preserving earlier tests and excluding already solved next tasks, the difference is +2.7 points with an interval spanning zero. Conditioning on that subset is not a randomized intervention. The results motivate cumulative obligations and later-task tests, not a universal decline rate.

[Agarwal and colleagues](https://arxiv.org/html/2601.13597v1) report activity gains and increases in complexity proxies under matched observational agent-adoption models. In contrast, [Borg and colleagues](https://doi.org/10.1007/s10664-026-10889-1) report no significant later evolution-time or quality effect in a controlled two-stage experiment with 151 participants using late-2024 assistants. Neither establishes a calibrated long-run maintenance burden for autonomous teams.

The deterministic sustainability model distinguishes nonblocking authorized maintenance liabilities D from unfinished demand W:

$$
D_{t+1}=D_t+K_t-R_t,\qquad W_{t+1}=W_t+A_t-Q_t-X_t.
$$

New liability K and verified retirement R share capacity with feature work Q. If baseline service cost is c, incremental service demand beta D, maintenance cost r and budget B, a simplified period constraint is (c+beta D)Q+rR ≤ B, with debt measured after any pre-service retirement. Mandatory security, functionality and procedural obligations are not eligible for postponement in this model.

Across 48 trajectories over 48 periods, each maintenance-reserve alternative improves final scope in four of sixteen assumption cells, ties nine and loses three. At high demand, initial zero debt and no debt-interest cost, feature-first admits 480 divisible units versus reserve20's 386, leaving debt 240 versus 5. With otherwise identical positive interest 0.25, feature-first admits 210.27 versus reserve20's 384.01, leaving debt 105.13 versus 4.01. The ranking reverses.

This model assumes perfect maintenance efficacy and omits uncertainty, fatigue and discrete dependencies. It teaches why horizon and inherited cost matter, not a fixed maintenance quota or an exponential debt law.

## 10. Apply the method: investigate an overloaded delivery system

Choose one meaningful delivery endpoint and a bounded observation period. Identify accepted scope and the actual governing obligations. Use existing records and disposable experiments unless native work has separately been authorized.

First reconstruct the offered work population: unique items, duplicate candidates, actual admissions, incomplete and abandoned work. Distinguish active from queued and blocked inventory. If the stage clocks are unavailable, explicitly mark them unknown.

Next locate the constraint with the smallest useful evidence. Compare stage readiness, occupied capacity, service demand, dependency order, failed attempts and authority holds. A review timestamp is not active reviewer labor; a provider envelope is not billed time. Check whether the apparent problem is actually invalidation, missing evidence, coordination or a defective detector rather than insufficient workers.

Compare the incumbent against a meaningful simple alternative, such as a fixed ceiling, targeted dependency ordering or a focused defect correction. Add adaptive dispatch, speculation or extra review only when there is a specific mechanism to challenge. Keep mandatory assurance constant in an economic comparison; if supplemental assurance differs, measure that difference explicitly rather than declare equivalence.

Measure unique admitted scope per horizon, residence including unfinished work, active and billed resources where available, rework, actual outcome and evidence applicability. Cost per admitted item is undefined if no item is admitted. If value is unknown, report it as unknown. Where equal-value admissions and incremental cost are genuinely measured, an illustrative break-even is v > delta C/delta Q for positive extra cost and scope; differences in timing, quality or unfinished work require additional terms.

The historical cases in the ledger establish specific failures, corrections and decisions, not a matched concurrency trial. A future empirical comparison would need equivalent tasks and native obligations, paired or randomized assignment, exact model/tool versions, actual review and agent effort, noncompletion, deployment and realized outcome. No particular operating point is qualified by the existing research.

## 11. Test your reasoning

**Exercise 1. Account for unique scope.** In five days, twenty unique items arrive, twelve are admitted and two abandoned. Initial inventory is five. There were thirty implementation attempts. Calculate final unfinished inventory and explain why thirty is not the delivery numerator.

**Exercise 2. Locate capacity.** Generation, review, qualification and authority can process 12, 6, 8 and 10 equivalent items daily. Demand is sufficient. What happens to the upper bound if generation doubles? If review rises to nine? State why a bound is not a forecast.

**Exercise 3. Recognize a WIP illusion.** Staged dispatch reduces peak active WIP from 48 to 8 without changing admissions or system residence area. Is the intervention worthless? What benefit and cost evidence would justify it?

**Exercise 4. Evaluate duplicate attempts.** Two reviewers each have conditional miss probability 0.2. Calculate the possible joint-miss interval and the independence value. Explain why choosing different model vendors is not proof of independence.

**Exercise 5. Challenge feedback.** In the stylized controller, k=1.5. Is the zero-delay local model stable? What about a one-step delay? Why is this not a real deployment recommendation?

**Exercise 6. Allocate capacity.** With unit service demands, generation capacity 12, review six and one-for-one transfer, find the two-stage equalization. If qualification is capped at eight, identify the first transfer that reaches the overall upper bound and one authority constraint that could make the transfer infeasible.

**Exercise 7. Interpret review outcomes.** A policy reduces absolute escaped items but processes fewer candidates and has a worse conditional escape share. What does each measure establish? What else is needed to rank it?

**Exercise 8. Reason about sustained work.** Explain the maintenance-reservation ranking reversal when debt interest rises from zero to 0.25. Which assumptions prevent applying the experimental reserve as a universal policy?

**Exercise 9. Design a real comparison.** Select a proposed concurrency increase. Describe an eligible matched comparison with the incumbent, including item identity, unfinished demand, shared capacity, oracle, authority, costs and a meaningful operational endpoint. State a result that would justify no change.

**Exercise 10. Read a bounded queue result.** In the constructed one-worker queue at four times the base arrival rate, unbounded intake delivers 5 useful and 19 late requests for 240 service minutes; the bound of two delivers 13 useful requests and rejects 11 for 130 service minutes. Check that both rows account for all 24 offered requests and compute useful requests per 100 service minutes for each. A colleague proposes installing the bound everywhere. Use the bursty row and the single-burst row of the table to answer, and say what the model does not count about the 11 rejected requests.

[Worked solutions and feedback](../practice/04-saturation-solutions.md)

## Engineering takeaway

Accelerated development creates value when its additional capacity improves the intended outcome. Candidate activity can outrun downstream service, amplify invalidation, or consume verification effort without increasing trustworthy admission. It can also improve delivery substantially when tasks are independent and capacity is available. Measure the actual constraint, preserve mandatory evidence, compare the smallest adequate alternatives, and include unsuccessful and unfinished work.

Chapter 5 examines the cost of the delivery mechanisms used to manage these constraints. More elaborate orchestration is not inherently better; its resilience, maintenance and marginal benefits need evidence of their own.

[Chapter 5: Pipeline complexity economics and resilience](05-pipeline-complexity.md) · Full research · [Chapter 3](03-change-propagation.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 04 v0.6 · Claim register · Historical ledger · Bibliography and source appraisal · Native and independent-review handoff.

The six campaigns comprise 4,416 + 1,632 + 1,088 + 3,168 + 1,980 = 12,284 stochastic treatment evaluations and 48 deterministic trajectories. They are different constructed models with different units and assumptions, not a pooled population or independent empirical sample. Native matched experiments, independent oracle evidence, longitudinal organizational measurements and reader comprehension remain open.

- The constructed admission-queue and durable-journal experiment, its pre-registration and result receipt ([issue #12](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/12)) and the [local reproduction procedure](../../../docs/reproduction.md). It is separate from the six campaigns above and adds a deterministic queue in virtual time, in which useful output falls past capacity under unbounded intake and a fail-closed bound helps under sustained overload but not under bursts, and a journal whose restart, crash and cancellation paths are executed by its tests.

## Continue the practical thread

Apply [Harbor Dispatch decision 4](../practice/harbor-dispatch-case.md#4-saturation-do-not-manufacture-a-larger-queue) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#4-saturation). [Laboratory 2](../practice/labs/cadence.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
