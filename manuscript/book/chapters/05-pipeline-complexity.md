# Chapter 5: Pipeline Complexity Economics and Resilience
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** compare a pipeline optimization against the actual incumbent; distinguish necessary coordination from avoidable complexity; evaluate retry, speculative integration and artifact handoff; recognize false acceptance at state and authority boundaries; and plan a reversible migration with a measurable lifecycle benefit.

Chapter 4 examined how development capacity can outrun downstream service. This chapter turns to the mechanisms used to manage that work. It develops the retained Chapter 05 research, including its exact-source comparisons, mathematical models, local durable-state experiments and unfavorable outcomes.

## 1. When optimizing the wrong thing makes the system worse

An anonymous consumer investigation recorded in Case F [case record] began with an apparently straightforward diagnosis: a lengthy CI campaign suggested that its tests or compilation were too expensive. Subsequent root-cause refinement reported that two representative consumers were instead occupying runners while waiting for a shared artifact. Their computation after the artifact arrived was short.

The repair activity itself had also activated the incumbent workflow fanout. Work intended to reduce verification cost was generating additional verification demand.

The external logs were not retained in this research, and the consumer remains anonymous. The historical closeout reports skill source changes and tests, not live consumer rollout, equivalent assurance or actual billing savings. This is a reported diagnostic correction, not a reproduced production capacity incident.

The example nevertheless motivates two important questions. First, what resource is actually being consumed, and what useful work is happening while it is consumed? Second, what new obligations and failure modes will an optimization introduce?

Pipeline optimization is itself software engineering. Its benefit should be measured after including its own construction, maintenance, operation and recovery.

## 2. Complexity is exposure, not a line count

A delivery mechanism can become difficult to operate because its graph, state, failure domains or authority relationships are poorly understood. Counting files or workflow steps cannot identify that difficulty by itself.

| Dimension | Questions to investigate |
|---|---|
| Structural | Which jobs depend on one another? What fanout, critical path or resource contention exists? |
| Semantic | Which subjects, attempts, policies, receipt versions and transitions must remain consistent? |
| Operational | Which credentials, services, quotas, persistence and recovery mechanisms are required? |
| Cognitive | Can an operator determine why a decision was made and recover safely? |
| Change and migration | Which producers, readers, policies and external effects must survive a version transition? |

A short script that implicitly coordinates several systems may have more consequential failure modes than a larger but explicit implementation. A central controller may simplify operator decisions, yet introduce a shared failure domain. A clean interface may reduce cognitive burden without removing the hidden maintenance obligation.

The literature reviewed in the original bibliography illustrates both directions. The [CircleCI operational study](https://rebels.cs.uwaterloo.ca/confpaper/2022/05/21/lessons-from-eight-years-of-operational-data-from-a-continuous-integration-service.html) covers 22.2 million builds across 7,795 open-source projects over 2012–2020. It describes heterogeneous resource use, including early termination and availability problems, rather than a universal cost per build. Studies of [workflow maintenance](https://arxiv.org/abs/2409.02366), [workflow evolution](https://arxiv.org/abs/2602.14572) and [caching](https://arxiv.org/abs/2604.13129) identify configuration change and maintenance work. The evolution study reports no conclusive LLM effect on maintenance frequency; the cache adoption study has selection differences between adopters and non-adopters.

Conversely, a [database CI/CD study by Fluri, Fornari and Pustulka (2024)](https://doi.org/10.1002/smr.2720) combines a literature review, before/after deployment measurements in three industrial database use cases (§6.2, Table 4) and interviews. It reports fewer failed deployments in the studied cases and describes relief from manual integration work. This bundled intervention does not isolate or quantify the effect of a specific control plane. The evidence supports investigating whether an automation replaces greater complexity elsewhere. It does not support a universal complexity penalty or universal automation benefit.

## 3. Compare eligible alternatives before ranking costs

The decision unit is an offered candidate, its applicable obligations, integration subject, execution context, policy, trust principal and authorized transition. Retain incomplete, cancelled, superseded and refused work in the denominator.

A mechanism is eligible only if it can establish and enforce the mandatory propositions for that transition. If evidence is incomplete, hold the decision or obtain adequate conservative requalification under the applicable authority. No assumed financial saving can establish an omitted mandatory property.

| Mechanism | Potential benefit | Additional exposure |
|---|---|---|
| Actual incumbent, unchanged | Familiarity and no migration | Existing defects and delays remain |
| Full qualification per change | Simple scope | Repeated work; inadequate oracle still inadequate |
| Fixed staged qualification | Early cheap failure detection | Independent feedback may arrive later |
| Static selection or reuse | Avoid demonstrably redundant work | Dependency inventory and stale receipts |
| Adaptive selection | Respond to changing demand and reuse | Telemetry, lag, drift and control overhead |
| Speculative integration | Overlap checks of anticipated prefixes | Stale prefixes and additional work |
| External coordinator | Common cross-system contracts | State consistency, credentials and recovery |
| Artifact dependency deferral | Avoid occupying workers while waiting | Artifact integrity, missing output and failure propagation |

These mechanisms are composable. The real incumbent may already implement several of them. Do not compare a sophisticated proposal only against an invented inefficient full-run baseline.

### The incremental cost model

For a stationary illustrative comparison, let F be the incremental fixed construction and migration cost, b the eligible benefit per candidate, and m incremental operating cost per candidate, in compatible units. Over N comparable candidates:

$$
B(N)=N(b-m)-F.
$$

If b>m, the break-even volume is F/(b-m). With positive F and b≤m, there is no finite break-even. Include actual maintenance, recovery, diagnosis, governance and retirement costs; if units cannot legitimately be combined, keep them as a vector rather than impose arbitrary prices.

For example, suppose a proposed selector avoids ten units per eligible candidate, adds four units of operation and costs 120 units to construct and migrate. Twenty candidates tie the incumbent. Thirty produce a net modeled benefit of sixty units. If upkeep increases to ten units per candidate, the initial investment cannot be recovered in the stipulated model. These are new instructional numbers, not observed savings.

The original maintenance sensitivity experiment varies demand, eligible avoided runner work, relative resource valuation, upkeep, fixed cost, horizon, operator effort and recovery cost. Across 1,296 constructed cells, 272 favor the candidate, 1,006 favor the incumbent and eighteen tie. These are equally enumerated assumptions, not probabilities. Even zero marginal runner price can coexist with a meaningful operator benefit; large runner savings can be outweighed by upkeep.

[Bouzenia and Pradel's resource study](https://doi.org/10.1145/3597503.3623303) reports 1.3 million workflow runs across 952 repositories and 23.7 million VM-minutes. Its previous-failure-first heuristic estimates 31.6% savings in failed-run time but only 1.1% across all runs in the study-defined paid tier. Those percentages have different denominators. Historical pricing, retrospective heuristics and lack of matched obligation equivalence prevent using them as an invoice forecast. The subsequent [configuration and usage study](https://arxiv.org/html/2604.17662v1) draws from the same original repository sample and fresh late-2024 runs; it is not an independent replication cohort. Configuration alone does not describe actual usage or human response to failure.

## 4. Resource dependencies can defeat an acyclic workflow

Imagine a runner pool with four slots. Four consumer jobs start, each requiring an artifact that a producer job has yet to create. The consumers hold their slots while polling. The producer needs one of those same slots.

~~~mermaid
flowchart LR
  C[Four waiting consumers] -->|Need artifact| P[Producer]
  P -->|Needs free runner| R[Four occupied slots]
  R -->|Held by| C
~~~

*Constructed resource-wait cycle. The declared job dependency graph can be acyclic even while resource dependencies form a cycle.*

The declared workflow may contain no cyclic job dependency, yet the resource allocation creates circular waiting. Adding a faster consumer computation does not resolve the cycle. A mechanism that defers consumer allocation until the artifact is available can remove the occupied wait, subject to correct producer failure propagation and artifact custody.

The Chapter 05 artifact-capacity experiment compares polling, explicit dependency deferral and inline execution across 108 constructed cases. For the four-consumer, four-slot successful-producer case:

| Mechanism | Virtual occupied work | Completed consumers | Elapsed result |
|---|---:|---:|---:|
| Polling | 240 ticks | 0 | Four censored at cutoff |
| Dependency deferral | 28 units | 4 | 22 ticks |
| Inline | 28 units | 4 | 28 ticks |

The polling result is a constructed capacity-cycle counterexample, not measured GitHub scheduler behavior. The tick convention permits producer completion and consumer start in the same tick; some terminal failure rows are filled from stipulated durations rather than traced. Neither deferral nor inline execution accepts missing or failed artifacts. Actual scheduling, provenance, retention and alternative failure paths require native evidence.

More generally, k consumers occupying runners for w time units while waiting consume k×w resource-time. This quantity is not necessarily added calendar delay. An optimizer that removes occupied waiting may improve capacity even if a producer's critical path stays the same.

The appropriate engineering action is to locate the resource dependency, not blindly introduce a coordinator. A native dependency or a bounded inline route may solve the problem with less operational exposure.

## 5. Selection, speculation and the actual incumbent

The first comparative model evaluates seven alternatives in six regimes with sixteen seeds and twenty candidates per trajectory, yielding 672 rows. Every modeled admission satisfies its three planted obligations and fixture authority.

In repeated-high conditions, the synthetic full/no-change reference costs 800 virtual units, static 672.375 and adaptive 467.938. In the no-reuse null condition, full costs 800, static 850 and adaptive 925. The ranking reverses.

However, the original comparison grants adaptive and static different reuse eligibility and charges merge-group overhead without representing its intended stale-base detection benefit. These are design limitations, not evidence of universal superiority or inferiority. A subsequent equal-reuse-scope model compares static and adaptive under 36 volume, hit-rate and churn combinations. Static wins 27, adaptive eight, with one tie. The adaptive signal is idealized; a deployed controller would introduce measurement and switching costs.

### Speculation on the intended integration subject

A separate experiment models the actual ordered accepted prefix, with a same-author serial reference and 648 trajectories. Every speculative candidate must establish evidence on the prefix that is finally consumed. Rejection of an earlier candidate invalidates later work if the prefix changes.

| Conflict parameter, capacity four | Window 1 work / elapsed | Window 2 | Window 4 |
|---|---:|---:|---:|
| 0 | 512 / 192 | 512 / 96 | 512 / 48 |
| 0.15 | 512 / 192 | 538.5 / 112.5 | 588.5 / 74.5 |
| 0.45 | 512 / 192 | 593.5 / 141 | 776 / 125 |

Precheck work of 320 is held constant and excluded from the integration elapsed measure. All trajectories terminate. The clean case offers a fourfold integration-stage elapsed improvement with no additional modeled detector work. The dense-conflict case uses approximately 51.6% more work at window four than serial, while reducing integration elapsed time. The model uses predecessor identity and fixed waves; it is not a GitHub merge queue emulator.

The tradeoff cannot be settled from work or elapsed alone. Consider actual delay value, capacity opportunity cost, stale evidence, fairness, maintenance and the relevant delivery endpoint.

### Audit the existing gate, not an imaginary one

The pinned Case G incumbent already contained change classification, conditional jobs and a terminal aggregate gate. Three source snapshots in the incumbent history contain six, eight and nine job IDs. Their text extents are 356, 473 and 628 lines, including the trailing empty line. These counts do not establish labor or causal complexity. Case G record has a historical run with six successful jobs, two skipped, 481 seconds of recorded occupied intervals and a 381-second job envelope. No matched replacement run or billing receipt exists.

The actual extracted terminal-gate Python body was executed locally for 737,280 constructed aggregate status combinations in 45 valid event/class contexts, plus 315 missing-job and 306 classifier-failure or malformed-output controls. Two executions agreed. Exactly one expected roster per context passed, including draft and unrelated-label no-op contexts with limited or no qualification scope. Five planted single-source gate changes were detected. The separate route table matched seven extracted job conditions in the limited interpreter. Native GitHub parsing, matrix roster, checkout and trusted classification were not established by these controls.

This is why the incumbent deserves substantive credit. An optimization should target its verified gaps rather than reconstruct its existing capabilities.

A separate 175-case structural perturbation tests shared and split routing maps. In each mechanism's 35 ready-route single-toggle cases, a shared mapping and a correlated split each allow 13 mandatory omissions and 22 unnecessary additions to agree with themselves. Independent split disagreement and a separate obligation floor catch all 35 in the stipulated fixture. Consolidating duplicated routing code may reduce maintenance, but if it also removes a distinct source of expected obligations, agreement can become meaningless. Separation alone does not establish independence.

## 6. Platform contracts and retry semantics

The retained provider appraisal documents GitHub Actions concurrency, required checks, merge queues and events at the research date. These are contract descriptions, not evidence of activation in a particular repository. Before applying them to a live system, confirm the current edition and actual configuration.

Concurrency groups can replace pending work and optionally cancel running work. The appraised optional maximum queue permits up to 100 pending entries and is incompatible with cancellation in progress; waiting order is not necessarily dispatch order. Superseding an earlier candidate in one PR is different from cancelling independent required work in another PR. A cancellation request does not establish that a remote effect stopped.

A merge queue uses a distinct integration subject and event. Its build concurrency and landing limits concern different mechanisms. A skipped job and a filtered workflow may produce different required-check behavior. A successful aggregate status is not evidence that the full applicable obligation roster executed on the intended subject. A cache restore is not a reusable qualification verdict.

These distinctions matter most when an operation fails. The historical Case A [case record] cohort compares nine before observations with four after observations under the same reported external authority. Occupied intervals total 40,280 and 6,771 seconds, respectively; mean duration falls from 74.59 to 28.21 minutes, approximately 62.18%. The earlier jobs were green despite refused writes, the later jobs failed. An additional after observation involved changed authority; a cancelled run had no job. The comparison is descriptive, not a causal saving or successful delivery. Source, cache and queue differed. The shadow selector predicted FULL and did not omit writers.

The historical Case A [case record] replay isolates a related false-success mechanism using real temporary Git and mocked SDK, push and ledger. The old route returns zero after failed refreshed SDK or key lookup; the fixed route returns 42 and 44. Ledger failure returns 43 in both, but typed failure appears only in the corrected route, and partial local state persists. Valid stale-key or deadline deferrals retain zero exit with typed deferral in the corrected implementation. Positive routes reach the second simulated push. The local fixture does not establish actual proof generation or provider admission.

The engineering distinction is between a terminal semantic or authority refusal, transient infrastructure failure, legitimate deferral, superseded subject, unknown result and interrupted effect. Each requires a suitable action.

The public retry cohort demonstrates why an attempt-count model must not be priced as a full execution model: all six first-attempt rosters were empty, and the later attempts returned 46 jobs altogether. No repeated executed job was established. Model admission/preparation, execution, retry coordination and recovery as distinguishable work, and preserve unknown costs. The expected attempt count below is a count of attempts, not an estimator of repeated detector executions without additional evidence.

For at most r retries after an initial attempt, the expected attempt count is:

$$
E[N]=\sum_{i=0}^{r}P(\text{first }i\text{ attempts all fail}).
$$

A geometric expression follows only for independent identical failures. Persistent shared outages and permanent authority refusals violate that assumption. Retry load can grow precisely when available capacity decreases.

The 18-case constructed retry experiment compares no retry, immediate bounded retry and budgeted/backoff. Under short outage and low arrival, immediate and budgeted both finish 22 valid jobs, using 34 and 31 attempts respectively. Under prolonged outage and high arrival, immediate uses 96 attempts and completes 60 successes; budgeted uses 78 attempts and completes 42. The latter leaves more unresolved work. Budgeting can contain amplification but sacrifice completion under a deadline. Neither case justifies a universal retry policy.

Published [failure-streak research](https://arxiv.org/abs/2610.41863) reports many failures following failures, including cases with unchanged source. The [unrelated build failures study](https://doi.org/10.1007/s10664-026-10874-8) finds variable diagnostic recall. A predicted unrelated failure is an investigation lead, not an automatic waiver of required evidence. The appraised studies are not calibrated retry probabilities for the repositories in this book.

## 7. Distributed state: a duplicate is not always the same operation

A coordinator may receive the same event twice, receive messages out of order or lose an acknowledgement after a destination has applied an effect. Each situation requires a precise contract.

A delivery identity should bind the relevant event, logical operation, exact subject, attempt, applicable policy and effect target. Retransmission of the same logical intent should not duplicate the effect. A different intent supplied under the same operation key is a conflict, not a successful deduplication.

The research first evaluated thirteen explicit gate vectors and 120 event permutations. A pass-only adapter accepted eleven negative gate cases. Forty permutations required reconciliation, but recovered success was stipulated in that model. It therefore cannot establish liveness. The subsequent 96 reconciliation combinations include 92 holds and share the author's predicate assumptions.

The local durable-state experiment then executed actual SQLite transactions with separate coordinator and effect stores. Sixteen named controls repeated identically. A transaction interrupted before commit rolled back; a keyed sink preserved one effect despite repeated delivery and lost acknowledgement. An unkeyed sink created two effects.

Two adverse controls are particularly important:

- Revocation between the coordinator's check and the separate destination write still permitted an effect.
- Reusing one operation key for a different intent was silently ignored by a duplicate-suppression statement, concealing the conflict.

These are actual local counterexamples under injected sequential schedules, not observed distributed production incidents. An inbox/outbox and idempotency key can help recover delivery, but cannot by themselves establish current authority at the destination.

~~~mermaid
sequenceDiagram
  participant C as Coordinator
  participant A as Authority
  participant D as Destination
  C->>A: Check generation 7
  A-->>C: Allowed
  Note over A: Authority revoked / generation 8
  C->>D: Apply generation 7 effect
  Note over D: Unfenced destination accepts stale intent
~~~

*Constructed stale-authority race. The numbers are illustrative; the local transaction counterexample demonstrates the underlying boundary.*

A more reliable effect boundary must enforce an applicable current authority condition in the operation that commits the effect, or use a justified coordination contract. [Chubby's lock service](https://www.usenix.org/legacy/event/osdi06/tech/full_papers/burrows/burrows_html/index.html) illustrates recipient-side sequencer validation, not a general guarantee for external provider mutations. An atomic check against a stale mirror is still a stale check.

## 8. Migration and rollback preserve effects and authority

A new coordinator or receipt format does not replace the old system instantaneously. In-flight work, old readers, retained receipts, deduplication state and external effects may survive a code deployment.

The migration/recovery fixture executes local SQLite transactions with a destination authority fence and effect record inside the same transaction boundary. It normalizes two wire formats to equivalent logical intent. Eighteen positive/refusal controls and three adverse controls repeat identically. Real child processes exit before commit (71) or after commit (72).

| Local control | Observed result |
|---|---|
| Exit before commit | Effect absent; retry creates one |
| Exit after commit, before acknowledgement | Effect retained; retry reports duplicate |
| Revocation after committed effect | Mutation retry refused; read-only reconciliation finds the effect |
| Old/new encoding retry | One logical effect |
| Rollback to old reader with fresh epoch | One retained effect |
| Missing or invalid proof, unsupported wire version, old epoch | Refusal |
| Different normalized intent under same key | Explicit conflict |

The three adverse controls are removal of destination fencing, concealed intent conflict and a locally atomic check against a stale authority mirror. The stale mirror permits an old-generation effect despite external authority change. The fixture uses synthetic grants and proof strings, sequential schedules except process death, and one local transaction authority. It does not exercise consensus, real network partitions, power loss, live provider fencing or cryptographic authentication.

The transition comparison distinguishes quiescent cutover, compatibility coexistence, hard switch and no change. A quiescent transition is safe only if every writer and in-flight destination mutation is actually fenced. Compatibility can avoid some interruption, but adds translation and retirement obligations. A hard switch dropping evidence or effect identity is not an equivalent-assurance comparator.

[Amazon's rollback-safety discussion](https://builder.aws.com/content/3F04j2yRAAMBuPSPs50xwXZqg01/ensuring-rollback-safety-during-deployments) describes preparation and activation with mixed-version readers and writers. The [F1 schema change paper](https://www.vldb.org/pvldb/vol6/p1045-rae.pdf) demonstrates intermediate compatibility states under specific storage and bounded-version assumptions. Neither establishes the correct migration for a particular CI system.

A rollback is not merely restoring old code. It must preserve the ability to interpret the relevant state, recognize already committed effects, maintain monotone authority and enforce current obligations. Irreversible effects may need a legitimate compensating action. Safe refusal is better than an unauthorized effect, but held demand and recovery effort remain costs.

## 9. Design for what an operator needs to know

A simple user-facing decision can hide complicated engineering without making the underlying engineering unnecessary. The important test is whether a reader or operator can obtain the evidence needed for the next safe action.

The operator identifiability experiment groups twenty-six constructed incidents by the values visible to an operator. If two incidents have identical visible fields but require different actions, a deterministic decision based only on those fields cannot be correct for both.

| Visible information | Minimum wrong classifications over the fixture if an action must be chosen |
|---|---:|
| Provider status alone | 16 |
| Plus route, event, draft and roster | 13 |
| Plus subject, attempt, artifact and source | 9 |
| All modeled reconciliation fields | 2 |

These are information bounds in a finite same-author fixture, not measured human comprehension. Even the final view cannot distinguish a hidden wrong oracle from legitimate qualification, or a lost acknowledgement from a particular unauthorized effect. More fields cannot supply truth that was never established. Abstention, independent observation or escalation may be required.

A useful operator view exposes intended scope, current subject, failed or missing obligations, authority, actual effect and the safe next action. Avoid adding fields that duplicate information or demand interpretation of the entire orchestration.

The operator evaluation protocol proposes matched tasks with stale receipts, missing predecessors, lost acknowledgements, conflicting intent, outages and rollback. Measure actual task correctness, recovery, time to safe action, active effort and unresolved cases. Randomize order and account for familiarity. This has not been run with people; no actual cognitive burden reduction has been established.

## 10. Apply the method: evaluate an optimization without overengineering it

Start with one observed delivery failure, delay or avoidable resource cost. Identify the actual incumbent mechanism, exact subject and binding obligations. Recover evidence about why the problem occurs. An assumed expensive test or an impressive architecture diagram is not a diagnosis.

1. Establish the actual requirement and authority. Separate technical assurance from a required procedural mechanism.
2. Identify the smallest change that can address the reproduced mechanism. Include no change, a focused correction and a native alternative where appropriate.
3. Test discriminating positive and adverse controls. Preserve valid deferral, failure, stale input, duplicate intent and relevant recovery behavior. Use read-only evidence or disposable fixtures unless separately authorized.
4. Compare equivalent eligible alternatives using total costs, including construction, observed work, delay, upkeep and migration. Retain censored demand and actual effect.
5. Plan transition and recovery. Specify current authority, compatible readers, effect identity, state custody, rollback boundary and a safe stopping condition.
6. Verify the result at the relevant boundary. If the local experiment does not establish native execution or actual benefit, retain that hold. Do not retire incumbent protections merely because a forecast is favorable.

The goal is a defensible, understandable decision, not a large optimization project. Where a narrow failure-handling correction suffices, a new stateful controller may be unnecessary. Where a coordinator genuinely replaces more operational complexity than it introduces, its added implementation can be justified. The research establishes conditions and counterexamples, not a selected architecture.

## 11. Test your reasoning

**Exercise 1. Calculate break-even.** A candidate costs 120 fixed units, avoids ten per eligible event and adds four per event. Calculate the tie volume and net benefit at thirty events. What if operation costs rise to ten?

**Exercise 2. Diagnose occupied waiting.** Four consumers occupy four slots while waiting for a producer requiring a slot. Explain why increasing consumer computation speed does not solve the problem, and identify two obligations a deferral design must preserve.

**Exercise 3. Compare speculative integration.** At conflict parameter 0.45, window four uses 776 work units versus 512 for window one and takes 125 elapsed units versus 192. Calculate relative work increase and elapsed decrease. Why do these not determine a winner?

**Exercise 4. Challenge a shared mapping.** A selector and gate both derive required jobs from one mapping. A mandatory job is accidentally removed from that map. Why can agreement persist? Propose a discriminating control that preserves legitimate scoped routes.

**Exercise 5. Interpret refusal and retry.** The Case A cohort's mean occupied duration drops approximately 62.18%, but all later observed comparable-authority jobs fail. What improved and what has not been established? When is another attempt appropriate?

**Exercise 6. Recover after lost acknowledgement.** A destination committed an effect before the process exited, and current authority is now revoked. Distinguish a read-only reconciliation, a duplicate mutation request and a new effect. Why is a local stale authority mirror insufficient?

**Exercise 7. Plan a compatible rollback.** New-format messages and committed effects exist while an older binary is restored. List the properties needed before the older reader can safely resume mutation. Explain why rollback might require a hold.

**Exercise 8. Evaluate operator evidence.** Two incidents present identical visible status and receipt fields but one has an invalid oracle. What does the identifiability result imply? How would you evaluate whether a proposed interface actually helps an operator?

[Worked solutions and feedback](../practice/05-complexity-solutions.md)

## Engineering takeaway

Pipeline optimization creates a new system to maintain. It can remove redundant effort, release occupied resources and reduce coordination burden, but it can also introduce hidden semantic state, new dependencies and expensive failure recovery. Compare the actual incumbent and the simplest eligible alternative, preserve truthful evidence and authority through migration, and require a demonstrated marginal benefit at the intended outcome.

Chapter 6 examines where evidence is produced and what must hold before it can support a decision in a different environment. That distinction is necessary for evaluating a common simplification proposal: moving qualification from hosted CI to another execution context.

[Chapter 6: Execution environment equivalence](06-execution-environment-equivalence.md) · Full research · [Chapter 4](04-agentic-development-saturation.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 05 v0.3 · Claim register · Historical ledger · Formal model · Experiment protocols and raw results · Bibliography · Adversarial review · Native validation handoff.

The original models and source replays establish bounded mechanisms under different assumptions. They do not constitute one comparable statistical population. Native equivalent-assurance architecture comparison, actual billing, operator comprehension, independent review and live migration/recovery remain open.

## Continue the practical thread

Apply [Harbor Dispatch decision 5](../practice/harbor-dispatch-case.md[case record]-complexity-price-a-real-mechanism-not-a-promise) before reading its [worked decision](../practice/harbor-dispatch-solutions.md[case record]-complexity). [Laboratory 5](../practice/labs/governance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
