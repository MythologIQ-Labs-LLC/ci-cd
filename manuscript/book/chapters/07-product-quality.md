# Chapter 7: Product Quality and Operational Consequences
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** distinguish successful delivery from correct and useful product behavior; construct obligation-specific user-journey evidence; evaluate containment and progressive exposure without confusing reduced exposure with better quality; interpret monitoring under missing data; and verify recovery beyond a successful rollback command.

The preceding chapters investigated the evidence and economics of qualifying software changes. This chapter asks whether the resulting product accomplishes the purpose for which it was delivered. It develops the retained Chapter 07 research, with its actual local experiments, historical provider observations and explicit limits on causal inference.

## 1. The release that passed qualification but failed to reach its destination

In a historical Case G release campaign, qualification succeeded, but the subsequent staging deployment and readback job failed. Authenticated acceptance was skipped. The staging rollback step succeeded and customer promotion did not proceed.

The associated issue [case record] report attributed the failure to a malformed staging secret. The provider step record establishes the downstream failure and recovery action, not that particular causal explanation independently. Later successful staging evidence establishes sealed content equality and scoped authenticated acceptance. A separate customer promotion records successful active-content readback and post-promotion checks. None supplies a complete user-outcome denominator.

This is a useful example of a delivery system containing a downstream failure rather than pretending that source qualification guarantees successful deployment. It is also a reminder that a successful rollback step is not proof of complete state restoration.

The same distinction appears in packaged software. Case I [case record] reports an unavailable release-backed add-on component despite passing stubbed tests and green CI families. A subsequent direct release inventory in the research corroborated the absence of the expected tag among 29 returned releases. It did not establish the absence of every possible distribution route or the present state of the product. The missing proposition was availability through the intended consumer journey, not merely the success of an isolated fetch fixture.

The question this chapter develops is not simply whether the pipeline completed. It is whether the relevant artifact, environment, user task and durable consequence satisfy the actual acceptance objective.

## 2. Define the intended outcome before selecting the metric

A merge, release and deployment are different events. So are exposure and use. Represent them as a partial order rather than a universal sequence.

~~~mermaid
flowchart LR
  M[Authorized merge] --> R[Identified release]
  R --> I[Consumer installation]
  R --> D[Authorized deployment]
  I --> E[Reachable behavior]
  D --> E
  C[Configuration or entitlement] --> E
  E --> V[Verified user journey and state]
  V --> U[Observed intended value]
~~~

*Conceptual example. Some transitions may be absent, combined or ordered differently in a specific product.*

| Event | Evidence to collect | Do not infer automatically |
|---|---|---|
| Merge | Exact integrated tree and legitimate admission | Distributed artifact availability |
| Release | Identified bytes and intended channel | Successful installation |
| Installation | Actual package and resolved dependencies in target | Correct behavior under workload |
| Deployment (placement) | Active version, configuration and target readback | Exposure to intended cohort or verified deployment |
| Exposure | Reachable behavior, entitlement, flag and cohort | Successful user task |
| Operational verification | Task result, state, timing and error observations | All hazards controlled or value realized |
| Realized value | Relevant user outcome, demand and comparator | Causation without an adequate study design |

For the accelerated-deployment measurement boundary used in this book, count a placement only after applicable operational verification; a placement event by itself remains a distinct observation. A library may be published without being deployed centrally. A SaaS feature may become reachable without new code. A desktop tool may require independent clean installation before an installed capability is established. Record an inapplicable transition explicitly rather than fabricate evidence for it.

DORA's [delivery performance metrics](https://dora.dev/guides/dora-metrics/) are useful measures of throughput and instability within their defined denominators. They are not a general product-quality score. The [2025 DORA research questionnaire, User centricity section](https://dora.dev/research/2025/questions/#user-centricity), includes respondents' agreement ratings about the priority of user value and experience. These reported attitudes are distinct from independently observed user-task outcomes. The original bibliography records the appraisal limits of these sources.

A faster release process can increase the rate of deployment without increasing the rate of useful outcomes. Conversely, a product intervention may benefit users without changing deployment frequency. The intended objective determines the outcome measure.

## 3. Quality is multidimensional, not an average of green checks

Let Q(a,e,w,t) represent a vector of scoped product properties for artifact a, environment e, workload or cohort w and time t. A requirement specifies a proposition, subject, acceptable outcome or tolerance, relevant context, oracle, authority and validity window.

For a proposed transition s with mandatory requirements R, admissibility requires:

$$
\operatorname{Eligible}(s)=U(s)\land H(s)\land
\bigwedge_{r\in R} A_r(s).
$$

U denotes legitimate authority, H the applicable noncompensable hazard and exposure constraints, and A_r sufficient admissible evidence for requirement r. Unknown mandatory evidence is not true. This is an evidence-based decision predicate, not an assertion of omniscience about the product.

A product may exhibit excellent response times but incorrect results. An authorized user may complete a task that an unauthorized user can also complete. A rollback may restore a compatible schema while losing a legitimate record. Combining those dimensions into a weighted average can conceal a mandatory failure.

The [ISO/IEC 25010:2023 public catalog](https://www.iso.org/standard/78176.html) describes a nine-characteristic quality model. The following teaching mapping draws from the research's provisional quality matrix, not a reproduction of normative clauses or a conformance assessment.

| Dimension | Example evidence | Common blind spot |
|---|---|---|
| Functional suitability | Expected output and completed task | Inadequate requirement or oracle |
| Performance efficiency | Tail latency and resources under workload | Average conceals slow cohort |
| Reliability | Failure, continuity and durable recovery controls | Short observation or correlated failure |
| Security | Actual invoked authorization and refusal behavior | Control reported enabled but never invoked |
| Interaction capability | Accessible task completion and error recovery | Screenshot or HTTP success |
| Compatibility | Real consumer versions and schema/ABI | Source-only test |
| Maintainability | Change and recovery effort | Proxy complexity without actual burden |
| Flexibility | Supported configuration and scaling behavior | Stale or unsupported setting |
| Safety | Applicable hazard controls and evidence | No observed incident treated as safety proof |

The appropriate obligations vary with intended use. For a small command-line tool, a focused real installation and task may be more informative than an elaborate synthetic environment. A compiler or proof tool requires semantic and negative-proof obligations that an installed-package check cannot replace. A security product needs observable activation and refusal, not only an enabled indicator. An embedded system may need target hardware and recovery evidence. Safety-critical and regulated products require applicable hazard, legal and independent assurance conditions; the research does not establish those conditions for a specific jurisdiction or product.

The number of checks is not the number of quality properties established. Chapter 1's obligation and oracle distinctions apply to every row.

## 4. A passing health check is not a successful user journey

The original offline package journey experiment provides a concrete demonstration. It constructs deterministic Python wheels, installs them with pip into fresh targets, starts the installed service on loopback, performs a health check, one denied checkout and five permitted checkouts, then reads actual SQLite records and handler timings.

There is no real payment, production identity, external traffic or sensitive data. The authorization check and user journey are deliberately constructed. The experiment compares five planted faults with a correct baseline and a benign JSON key-order variation, in two fresh campaigns.

| Detector portfolio applied to the same observations | Fault mechanisms detected in each campaign | Correct/benign false refusals |
|---|---:|---:|
| Health only | 0/5 | 0/2 |
| Health and status | 2/5 | 0/2 |
| Add semantic response and durable-state checks | 4/5 | 0/2 |
| Add median handler latency below 80 ms | 5/5 | 0/2 |

The health endpoint responds even when a permitted task produces the wrong price or duplicates a durable record. A missing payload and a fake-header authorization bypass are detected by the status checks. Wrong price and duplicate writes require inspecting the response and durable state. A deliberately slow handler passes the functional assertions but exceeds the stipulated latency threshold.

In both campaigns, the baseline, wrong-price, authorization-bypass, duplicate-write, slow-handler and benign variants execute the same checkout line IDs, 10–15. That is a selected line trace rather than full branch coverage. Its equality shows why executing the same code is insufficient evidence that the required behavior occurred.

The baseline median handler durations are 1.392 and 1.386 milliseconds. The deliberately slow variant produces 152.006 and 152.441 milliseconds. Five accepted attempts per variant and a planted 150-millisecond delay are not evidence of a production latency distribution or a calibrated SLO.

The strongest portfolio catches all five planted faults because it was designed to distinguish them. It is not an independently derived or complete oracle. The two raw campaigns and second results retain all variant identities and observations. A matching digest across repetitions establishes fixture reproducibility, not the general quality of deployed software.

There is nevertheless a practical economic lesson: the detector portfolios operate on the same recorded observations. If admissible observations already contain the relevant response, state and timing, another assertion may add assurance without running the entire journey again. Whether that reuse is legitimate depends on the applicability rules developed in Chapters 2 and 3.

### What coverage and mutation studies contribute

The [Inozemtseva and Holmes study](https://doi.org/10.1145/2568225.2568271) examined 31,000 constructed test suites from five Java projects. When suite size was controlled, the relationship between coverage and mutation-based effectiveness was low to moderate. Coverage remains useful for locating unexercised structure; it is not a calibrated correctness probability.

[Just and colleagues](https://doi.org/10.1145/2635868.2635929) examined 357 historical Java faults in five well-tested projects. Their results support a relationship between mutation and real-fault detection beyond structural coverage, while 95 faults remained uncoupled to the generated mutants, including 63 for which no appropriate mutation operator could be identified (a further seven needed an operator missing from the selected set). The study's historical linkage and operator selection limit transfer.

The [Google spec-driven test-generation publication summary](https://research.google/pubs/grounding-ai-agents-in-contracts-an-empirical-evaluation-of-spec-driven-test-generation/) reports a 9.8-percentage-point increase in bug detection and a 2.5-point branch-coverage increase for a selected comparison. The underlying methods, denominator and multiplicity were not fully established by the summary. These are not general agent uplift estimates.

The sensible conclusion is not to abandon coverage or mutation testing. Use them for the propositions they can establish, and challenge missing semantics with appropriate user, state, security and performance observations.

## 5. Distinguish successful refusal, deferral and false success

The Case A [case record] investigation provides an exact historical source example. The research recovered the land-register.sh source snapshot at revision [source identity withheld] and executed it in disposable actual Git repositories with stubbed push, ledger and SDK.

Five of six desired status classifications matched. In the adverse case, the refreshed census SDK returned exit nine, but the historical shell script returned zero and recorded no evidence. A deadline deferral and a changed-MIR-key deferral also returned zero, with distinct messages and no SDK invocation. The two campaigns produced identical JSON.

An exit-status-only caller cannot distinguish those three zero-exit outcomes. Legitimate deferral is not the same as a failed census or completed qualification. The exact source replay demonstrates the local control-flow mechanism. It does not establish that a historical native proof escaped, that an actual downstream gate admitted it, or that a current implementation still behaves that way.

See the harness and raw results. No production operation or repository source repair was performed.

This reinforces a general verification practice: specify the required observable effect and distinguish the legitimate terminal states. A successful refusal can be the expected result for a negative security test. A refusal to perform a requested authorized operation may indicate a functional defect. Status must be interpreted against the actual obligation.

The external Case D reports [case record] and Case D record describe missing Windows qualification and reportedly absent installed hooks despite an enforcement status. The historical closed checklist [case record] retained unchecked Windows criteria. These records motivate real invocation and audit controls; neither issue closure nor the unchecked checklist alone establishes actual execution or corrected behavior. Native reproduction remained unavailable.

## 6. Limit exposure without confusing it with correctness

Progressive delivery, feature toggles and shadow traffic can reduce the consequences of particular residual faults. They do not replace mandatory pre-exposure assurance. Where a known hazard cannot permissibly occur even once, deliberately exposing a small cohort does not make the strategy eligible.

For cohort g, let lambda_g(t) be request intensity, x_g(t) the reachable candidate fraction, and p_g(t) the conditional harm probability. A simplified expected affected-request model through effective stop time tau and horizon T is:

$$
E[H]=\int_0^{\min(T,\tau)}
\sum_g\lambda_g(t)x_g(t)p_g(t)\,dt.
$$

The stop time includes detection, decision, actuation and convergence, not merely the first alarm. The model assumes the relevant harmful exposure is represented by the candidate fraction. A shared dependency affecting incumbent traffic invalidates that partition. Distinct affected users also require deduplicating requests.

For an illustrative workload of 100 requests per minute, ten percent candidate exposure and a conditional harm probability of one half, a four-minute effective stop implies twenty expected harmful requests under constant conditions. Full exposure implies two hundred under the same assumptions. These are constructed expectations, not incident predictions. Correlation, unequal traffic and continued effects after stop require stronger modeling.

The [Google SRE canarying guidance](https://sre.google/workbook/canarying-releases/) emphasizes representative comparisons and meaningful signals. [Feature toggle guidance](https://martinfowler.com/articles/feature-toggles.html) explains the additional testing and carrying burden created by different flag configurations. [Azure safe deployment guidance](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments) includes predeployment gates, monitoring and recovery considerations. They are design guidance, not measured causal efficacy for the repositories studied here.

### Correcting an unfair comparison

The original exposure experiment modeled 24 trajectories. Only nineteen initial harm predictions matched: three omitted shadow side-effect suppression, and two confused offered demand with cumulative candidate exposure. The first model also treated missing telemetry differently for full and progressive strategies.

The corrected matched-demand model allocates each of 1,000 offered requests to candidate or unchanged incumbent. Shadow work is additional processing. All candidate strategies share the same missing-signal hold. Three strategies with a known hard hazard are excluded before ranking. Of 44 dispositions, 41 are eligible and balance offered traffic.

| Constructed scenario | Full harm | Canary harm | Shadow harm |
|---|---:|---:|---:|
| Clean | 0 | 0 | 0 |
| Common fault, sensitive signal | 100 | 10 | 0 |
| Missing signal | 100 | 10 | 0 |
| Delayed detection | 400 | 40 | 0 |
| Excluded cohort | 10 | 10 | 10 |
| Late rare fault | 1 | 1 | 1 |
| Blind signal | 1,000 | 640 | 600 |
| False alarm | 0 | 0 | 0 |
| Committed-write-only fault | 100 | 10 | 100 |
| Shared dependency | 100 | 100 | 100 |

In the clean case, full, canary and shadow strategies serve 1,000, 640 and 600 successful incremental candidate journeys respectively. In the blind case, every candidate exposure is harmful. Lower harm counts then arise from unequal candidate exposure, not a demonstrated quality improvement. Shadowing cannot observe a defect dependent on committing a write; its suppressed side effects are an assumption of the fixture. The shared-dependency case exposes both incumbent and candidate traffic to the fault.

In the false-alarm case, the three strategies stop after 100, ten and zero candidate successes. Those foregone outcomes belong in the comparison. The modeled incumbent is safe and lacks the new feature by stipulation, not as an observed property of a real product.

The raw results retain those denominators. With the research's illustrative benefit and harm weights, the ranking changes across fault and clean conditions. Increasing the harm weight reverses the excluded-cohort shadow result from +76 to −14. These are hypothetical units rather than measured user value or costs. The evidence establishes conditional containment and counterexamples, not a preferred exposure strategy.

### A flag is itself an evidence boundary

The Case G [case record] draft distinguished optional issue reads from unavailable evidence. The source-derived flag replay uses selected exact gateway and presentation excerpts with type annotations removed and helpers stubbed.

All ten original controls match. A deliberately default-on mutant fails four controls, a stale-cache mutant five, and an unavailable-as-empty presentation mutant one. These ten discriminating failures across forty evaluations are intentionally planted, not established product defects. The original available-empty case shows "No open issues"; unknown availability shows "Issues not shown."

The distinction is operationally consequential. Turning off a feature should not leave its prior cached scope exposed. Missing evidence should not be reported as a successful empty result. Test enabled and disabled, missing and malformed values, cache behavior and permission changes. This isolated replay does not establish atomic propagation, actual service authorization, browser execution or current deployment behavior.

## 7. Monitoring must distinguish no harm from no observation

An alarm is a detector with its own sensitivity, scope and error behavior. A small successful canary is weak evidence against faults concentrated in rare or excluded cohorts.

Under independent Bernoulli opportunities with harm probability p and known detector sensitivity d, with no false positive and a fixed sample of n, the chance of observing no positive is:

$$
P(0)=(1-pd)^n.
$$

The one-sided 95% upper bound for p after zero observed positives is:

$$
p_\mathrm{upper}=\min\left(1,\frac{1-0.05^{1/n}}{d}\right)
$$

when d is positive and known. With n=1,000 and d=1, the upper bound is about 0.299%. A true probability of 0.0001 still produces no observed positive approximately 90.48% of the time. Unknown or zero sensitivity does not provide a useful bound. These formulas are not valid merely because a dashboard counts one thousand requests; dependence, censoring, adaptive stopping and changing populations matter.

### Cohort support

For sampling n requests without replacement from N, with K affected requests in the finite population and an adequate detector, the probability of selecting none is:

$$
P(\mathrm{miss})=\frac{\binom{N-K}{n}}{\binom{N}{n}}.
$$

The statistical boundary experiment calculates a miss probability of approximately 0.346928 when 100 of 1,000 requests are sampled uniformly and ten are affected. If the affected cohort is excluded, the probability is one. With a single affected request, uniform sampling misses it with probability 0.9. Oversampling all ten affected requests eliminates sampling misses in this idealized example, but a blind oracle still fails.

Representative cohort support and detector sensitivity are different requirements. Stratified observation needs legitimate access, appropriate weighting and privacy safeguards. A large sample from the wrong population does not establish safety of an excluded group.

### Repeated monitoring changes the statistical decision

The original exact finite model propagates binomial probabilities for five monitoring looks at 20, 40, 60, 80 and 100 independent opportunities. The stipulated null probability is 0.05. It compares a single terminal upper-tail test, naive repetition of that test and a five-look Bonferroni allocation.

| Rule | Probability of stopping under stipulated null |
|---|---:|
| Terminal test at alpha 0.05 | 0.028188 |
| Five naive tests at alpha 0.05 | 0.086453 |
| Five tests at alpha 0.01 | 0.015886 |

The discreteness of the test produces conservative terminal and Bonferroni values. Repeated naive peeking exceeds the nominal five-percent level in this fixture. Lower false-stop risk trades against sensitivity and expected sample count. All nine probability conservation checks passed.

These thresholds are instructional results, not a recommendation for real rollout monitoring. Estimated control rates, correlated traffic, delayed labels, multiple metrics and changing assignments require a validated procedure. [Lindon, Sanden and Shirikian's sequential monitoring work](https://arxiv.org/abs/2205.14762) provides a relevant methodological reference; the original research did not reproduce its performance results.

### The denominator can reverse a conclusion

Consider two systems offered 1,000 eligible user journeys each. The incumbent succeeds on 900 and reports all 1,000. The candidate succeeds on 800, but all 200 failures disappear from its telemetry.

| System | Successes | Observed journeys | Observed success rate | Actual fixture rate |
|---|---:|---:|---:|---:|
| Incumbent | 900 | 1,000 | 90% | 90% |
| Candidate | 800 | 800 | 100% | 80% |

The actual fixture ranking is opposite the reported ranking. In a real case where the missing outcomes are unknown, the candidate rate is bounded between 80% and 100%, not established at either extreme. Superiority over the incumbent's 90% is not identified.

This is a constructed missingness example from the retained statistical experiment, not measured production data. Preserve offered eligible demand, observed and unobserved outcomes, assignment, retries and unique user identity where authorized. Do not divide by the number of completed telemetry events and call the result user success.

The statistical raw results preserve all nine sequential trajectories, five cohort calculations and two missingness arms. The research also cites the [sample-ratio mismatch literature](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/) and [online experimentation guidance](https://doi.org/10.1186/s13063-020-4084-y). An authorized experiment can test incremental benefit, but cannot authorize exposure to an otherwise impermissible hazard.

## 8. Rollback is a mechanism; recovery is an outcome

A version transition can restore code without restoring the state and effects that matter to users.

The actual SQLite recovery experiment performs local schema changes, inserts, backup and restoration in disposable databases. Seven predeclared controls matched twice with identical recorded JSON.

| Recovery mechanism or observation | Actual fixture outcome |
|---|---|
| Atomic abort | Original schema and row preserved |
| Old reader after committed rename | Query fails |
| Compatible fix-forward query | Both records preserved |
| Restore earlier backup | Original schema and checkpoint row restored; later legitimate row lost |
| Integrity check after backup restoration | Returns ok despite missing row |
| Local external-effect surrogate | Earlier effect survives database restoration |

The local effect file is an analogue of an external action, not an actual external transaction. This experiment does not evaluate concurrent distributed recovery, real compensation or service recovery times. Its positive atomic-abort control matters: not every rollback is insufficient, and fix-forward is not universally preferable.

Recovery must be defined by the obligation: compatible artifact and configuration, durable data and external contract, intended user journey, and known residual effects. A successful integrity check confirms a different property from completeness of user data. A backup can be internally valid and still violate the required recovery point.

### Historical positive and adverse recovery evidence

The Case E distinct-version rollback run establishes a scoped hosted development-package exercise: upgrade, rollback, roll-forward, corrupt-target refusal and preservation of three sentinel files. The original receipt explicitly marks release qualification false. It does not establish full model-state migration or an independently executed customer installation.

Case G's rollback and restore runs record both Worker version transitions and readback. The associated [case record] report describes tool counts and binding comparisons. The interval of roughly 233 seconds from full old-pair readback to the first restored transition is not incident downtime. The exercise was deliberate; all-state and all-user restoration are not established.

The historical Case I [case record] installed comparison reports positive upgrade and rollback observations alongside a preexisting Windows native SQLite defect. An inherited defect should not be attributed to the candidate without evidence, but its persistence also cannot be treated as proof of a healthy product. Individual reported activation timings are not population performance estimates.

The public [Cloudflare November 18, 2025 outage report](https://blog.cloudflare.com/18-november-2025-outage/) reports an internal Workers KV and Access bypass at 13:05 UTC, a shift of focus to restoring the Bot Management configuration at 13:37, global deployment of a corrected configuration at 14:30, and full operational restoration at 17:06 (incident timeline). The operator's record illustrates the distinct recovery endpoint, not an independently verified all-user outcome. [Ghosh and colleagues' Teams incident study](https://www.microsoft.com/en-us/research/wp-content/uploads/2022/09/3542929.3563482.pdf) examines 152 selected resolved or mitigated high-severity incidents with complete postmortems; rollback appears in 22.4%. Excluded incomplete records and the selected incident population preclude a deployment risk or causal superiority estimate.

Prepare recovery evidence before exposing changes whose state may become incompatible. A legitimate plan may include compatible rollback, fix-forward, isolation, reconciliation or compensation. Irreversible consequences cannot be erased simply by restoring the preceding version.

## 9. Compare quality and economics at the same outcome boundary

The historical ledger contains other useful distinctions. Case B v0.4.6 publication has successful release and consumer-style verification steps, while Case B record retains independent consumer attestation work. Download counts do not measure installs, proof correctness or useful tasks. Case J [case record] records a real browser-journey hold; the green predecessor gate skipped six jobs under its applicable draft policy. That is not evidence that all user acceptance criteria executed. Case A [case record] remained draft at the chapter's historical checkpoint despite predecessor source-test success. These cases are historical observations, not current status reports or equivalent-assurance process alternatives.

Within the feasible set defined in Section 3, a simplified finite-horizon net value model is:

$$
V_s=\sum_{t=0}^T \delta_t[B_s(t)-C_s(t)-L_s(t)].
$$

B is realized incremental benefit, C lifecycle cost, L consequence loss, and delta_t a declared time weight or discount factor. All terms must use legitimately compatible units and avoid double-counting. When they cannot be converted, retain separate outcome and cost dimensions. The model does not monetize noncompensable obligations or authorize trading away safety.

Consider a newly constructed comparison between eligible interventions. One saves 100 resource units but creates 150 additional consequence units under a compatible valuation; its incremental net is −50. Another costs 40 extra units but avoids 60 consequence units; its incremental net is +20. Both examples depend on the stipulated valuation, equal mandatory assurance and comparable demand. Actual consequence and benefit are unknown in the historical repository cases. They cannot be filled with hypothetical numbers and described as observed ROI.

The unchanged product must remain a meaningful comparator where eligible. Additional monitoring can improve containment or create false stops, delays and maintenance burden. An intervention that prevents a specific harmful exposure can be valuable while serving fewer successful feature journeys. Report both, along with costs and uncertainty. Chapter 8 develops the complete lifecycle and portfolio comparison.

## 10. Apply the method: verify a user outcome

Choose one intended user or consumer journey and one transition. Begin with a read-only investigation or a disposable local fixture.

1. Define the intended result, eligible population, required state and applicable quality/hazard obligations. Record actual authority.
2. Identify the exact artifact, installation or active deployment, environment, reachable feature and cohort. A repository head alone is insufficient.
3. Define a justified oracle for the actual journey. Observe result semantics, durable state, status and relevant timing. Include positive and adverse controls, such as valid denial, missing resource or duplicate effect.
4. Trace eligible demand and telemetry. Distinguish absent signal, failed observation, unknown cohort, legitimate empty result and actual success. Preserve retries and censored outcomes.
5. If evaluating progressive delivery, require pre-exposure assurance, representative signals, permitted cohort and a valid stopping and recovery contract. Test missing and delayed signals, shared dependencies and write-only faults.
6. Verify recovery at the required state and user boundary. Check for lost or duplicate records, compatibility and residual effects, not only version readback.
7. Compare eligible alternatives using actual delivered outcomes and lifecycle costs. If evidence or authority is insufficient, identify the next required observation rather than manufacture a ranking.

A small real installation exercise and a discriminating oracle may be enough to establish a bounded requirement. A production experiment, actual customer exposure or protected service operation requires separate legitimate authorization. The exercises do not grant it.

## 11. Test your reasoning

**Exercise 1. Distinguish delivery endpoints.** A release publishes a package and a source-level suite passes. A user cannot install an optional component through the intended channel. Identify the established and missing propositions and one useful next observation.

**Exercise 2. Add an oracle, not just a rerun.** In the offline checkout fixture, a health check passes, permitted requests return success and the same source lines execute. A price is incorrect and a durable row duplicated. Explain which additional observations distinguish the two defects.

**Exercise 3. Model containment.** Under the constructed constant workload of 100 requests per minute, 10% candidate exposure, harm probability 0.5 and a four-minute effective stop, compute expected affected requests. Explain why the formula fails for a fault affecting the shared incumbent dependency.

**Exercise 4. Compare exposure policies.** The blind-signal model records 1,000/640/600 harmful requests for full/canary/shadow. Does shadow establish better product quality? What denominator and positive outcome should be reported?

**Exercise 5. Interpret zero events.** With 1,000 independent fixed-horizon observations, known perfect detection and no observed positive, calculate the approximate upper 95% bound. What changes if an affected cohort is excluded or detection sensitivity is unknown?

**Exercise 6. Challenge sequential monitoring.** In the stipulated finite model, five naive looks have null stop probability 0.086453. Explain why this differs from nominal alpha 0.05, and why the Bonferroni example is not a universal production policy.

**Exercise 7. Diagnose missing telemetry.** A candidate reports 800 successes out of 800 observed eligible journeys, from 1,000 offered. The incumbent reports 900 of 1,000. Derive the candidate success interval without assuming the missing outcomes. Is superiority established?

**Exercise 8. Test recovery.** A restored database passes integrity checking and opens in the old binary, but a legitimate post-backup row is absent. Is recovery complete? What should be observed before accepting restoration?

**Exercise 9. Evaluate a proposed release improvement.** A team claims a cheaper delivery route based on fewer CI minutes and a successful rollout. Design a matched comparison including mandatory evidence, actual user journey, exposure, recovery, demand, maintenance and missingness. State one justified no-change outcome.

[Worked solutions and feedback](../practice/07-quality-solutions.md)

## Engineering takeaway

A delivery mechanism is valuable when it establishes the appropriate conditions for a useful and trustworthy product outcome. Successful qualification, installation, deployment, exposure and recovery are different propositions. Design evidence around actual consumer behavior and durable consequences, retain missing observations and negative findings, and require legitimate authority before experimenting with exposure. A green pipeline is useful information; it is not the product itself.

Chapter 8 expands the economic comparison across the entire lifecycle and portfolio of work, including costs and consequences that no individual CI job can account for.

[Chapter 8: Lifecycle and portfolio economics](08-lifecycle-portfolio-economics.md) · Full research · [Chapter 6](06-execution-environment-equivalence.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 07 v0.5 · Quality matrix · Claim register · Historical ledger · Bibliography · Formal model · Experiment protocols · Adversarial review · Closure crosswalk · Independent validation handoff.

The original research preserves actual local mechanisms, constructed exposure models, reported and directly observed historical records, and exact probability calculations. They are not a pooled empirical population. Actual matched process economics, independent oracles, full native and service verification, verified user outcomes and applicable product-specific authority remain unestablished. Live rollout evidence and actual reader comprehension remain unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 7](../practice/harbor-dispatch-case.md#7-product-outcome-the-release-that-did-not-work) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#7-product-outcome). [Laboratory 4](../practice/labs/recovery.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
