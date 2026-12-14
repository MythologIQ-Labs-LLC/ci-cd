# Chapter 10: Evaluating an engineering control: advisory control as an author-side case study
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** evaluate an engineering advisory procedure against its actual incumbent and simpler alternatives; distinguish demonstrated behavior from declared capability; challenge dependency, execution and evidence boundaries; reproduce a historical failure and correction without inventing causal savings; and choose among retention, simplification, supplementation, replacement and no change.

This chapter uses advisory control as a worked example of evaluating an engineering control that its investigator helped develop. The retained Chapter 10 research is a bounded author-side assessment, not an independent evaluation. A separate AI manuscript review identified limitations in how this assessment was presented; it did not independently establish whole-system efficacy. Independent empirical acceptance and overall comparative superiority remain unestablished.

The preceding nine chapters examined the properties that a trustworthy delivery system must preserve. This final chapter turns those principles on the method used to investigate delivery systems. If our own method cannot survive its own standards, those standards are not very useful.

## Before the case: what advisory control is

advisory control is an authored skill: a portable package of engineering instructions, decision rules, examples and optional executable reference mechanisms. Its intended user is an engineer or agent assessing a continuous-integration problem. It is not a CI provider, an automatically installed gate or an authority that can approve its own recommendations. The pinned skill instructions define the investigation workflow and adapt its depth to the task. The bundled procedure contract describes the obligations for a proposed selective-execution mechanism, including actual execution and final accounting. A narrow correction need not install every bundled tool.

Think of a CI system with a failing required check, repeated unnecessary work or an unreliable release path. An investigator using advisory control first identifies the actual delivery objective, source revision, applicable obligations, existing check and authorization. The investigator inspects the real workflow and evidence, chooses the smallest credible investigation, compares alternatives, tests a proposed correction and reports the resulting qualification and unresolved conditions. If provider access or mutation authority is missing, the investigation can still return bounded findings without changing the system.

### Three layers with different responsibilities

| Layer | What it does | What it does not establish by itself |
|---|---|---|
| Authored procedure | Guides an engineer or agent to investigate, compare, test and disposition CI controls | Correct execution of its instructions or permission to change the system |
| Optional reference tools | Classify changes, rank declared strategies, examine overlap, plan and execute registered obligations, reconcile receipts and supported source | Complete semantic discovery, independent provenance or every provider's effective runtime behavior |
| Consumer integration | A project or product supplies policies, actual commands, invocation, output handling and any enforcement | Correct installation, current authority or equivalent assurance merely by importing code |

The workflow example supplied with the skill is an integration design, not proof that any consumer runs it. It uses trusted-base policy and executor inputs, a separately checked-out candidate, selected verifier jobs, and a final gate. It distinguishes draft deferral from actual ready-candidate qualification. The native provider still controls protected admission and evaluates the actual required check. Misconfigured branch protection could accept the wrong status, so the investigator must verify the provider boundary rather than infer it from a green reference-script result.

~~~mermaid
flowchart TD
  A[Authorized objective and applicable obligations] --> B[Engineer or agent following the authored procedure]
  B --> C[Inspect incumbent and compare alternatives]
  C --> D{Selective execution justified?}
  D -->|No| E[Incumbent or narrower adequate route]
  D -->|Yes| F[Trusted policy and executable obligation plan]
  F --> G[Execute actual candidate checks]
  G --> H[Reconcile scoped receipts]
  H --> I[Consumer checks native authority and complementary evidence]
  E --> I
  I --> J[Authorized admission or hold]
  J --> K[Observe delivery and product outcome]
  C -. Optional advice and static analysis .-> F
~~~

*Conceptual integration boundary derived from the pinned skill and reference workflow. It is not a deployed service map. Every consumer must independently establish the applicable authority and effect boundary.*

### How an investigator invokes the mechanisms

A user can begin with a request to diagnose a CI problem using the skill's instructions in a compatible host. The required inputs are the authorized repository, exact candidate/base, target outcome, existing rules and relevant evidence. This is not an instruction to execute untrusted code. For selected offline analysis, the pinned package also exposes Python command-line entry points. From the downloaded, pinned package root, the following illustrates a declared-strategy evaluation using its bundled example:

~~~sh
python scripts/ci_strategy_fit.py --input examples/ci-strategy-fit-fixture.json
~~~

The result ranks declared options for investigation and explicitly labels qualification NOT_QUALIFIED and savings NOT_MEASURED_BY_THIS_TOOL. That is a useful distinction: an advisory calculation is not a passed test. The category classifier supports `--repo`, `--base`, `--head` and a trusted `--policy`; the separate planner provides `plan`, `execute`, `receipt` and `qualify` subcommands. The source reconciler consumes a root, scenario input and source map and can require a supported static pass. The exact classifier, planner and reference workflow are kept with the withheld research materials and are not part of this edition. The command is illustrative, source-verified, and not rerun for this editorial correction; compatible Python/Git and trusted fixture inputs are required for the relevant tools.

Case G is a separate product integration. The transfer record records two pure evaluator subsets from advisory control v1.6.2 (strategy and overlap), a file-loading/CLI adapter and product-specific wrappers. Its `product interface` interface uses those evaluators; the whole authored skill, classifier, planner and source reconciler were not imported by that transfer. A host's actual invocation, provider permissions and effects remain separate evidence. The component table in section 2 identifies precisely which surfaces the research tested.

## Before the case: evaluate a control you own

The following method applies equally to a CI advisor, test selector, cache, merge gate, review procedure or other engineering mechanism. The owner of the mechanism does not get to select only favorable tests or claim independence by rerunning them in another process.

| Step | Investigation question | Required output before advancing |
|---|---|---|
| 1. Define the intended effect | What failure or burden is this supposed to change, for which exact subject and decision? | Scoped proposition, applicable technical and procedural obligations, authorized boundary |
| 2. Observe the incumbent | What actually happens today, including valid success, failure, hold, retries and delivered outcomes? | Source-bound baseline, denominator and unresolved observations |
| 3. Choose comparators | Could a simpler script, native check, manual procedure or no change establish the same obligation? | Comparable eligible alternatives and explicit exclusions |
| 4. Try to falsify the mechanism | Can a missing dependency, wrong input, unreachable oracle, malformed receipt or wrong principal produce false assurance? Does a healthy control still pass? | Prospectively defined positive/adverse tests, actual execution receipts, retained nulls and counterexamples |
| 5. Check the effect boundary | Is the observed result sufficient for the intended target and actual authority? Can the operator interpret it? | Native or complementary evidence where required; explicit hold if absent |
| 6. Measure incremental value | Does the alternative improve lifecycle burden at equivalent assurance and delivered outcome? | Matched measurements or a bounded sensitivity analysis explicitly identified as a model |
| 7. Decide and requalify | Is retention, simplification, supplementation, replacement or no change justified? | Conditional recommendation, named residual risks, authorized change/rollback and independent adjudication where required |

For a small verified defect, several steps may collapse into a single safe reproduction and narrow correction. For a consequential admission or release mechanism, they may require separate evidence producers, native verification and an explicit transition. Do not impose a larger method than the question requires, and do not omit a binding obligation to make a mechanism look cheaper.

Use this method as the reading spine for the case: sections 1–2 establish the baseline and implementation; 3–6 challenge the mechanisms; 7 examines a real bounded correction; 8 compares costs; 9 examines interpretation; 10 returns to the decision. The worked examples preserve the difference between a property of the tested component, the contribution of the procedure, and the actual delivered outcome.

## 1. An improvement that did not deliver the artifact

The historical Case A [case record] campaign explicitly identifies advisory control v1.7.0 as its primary investigation workflow. The reported problem included writer jobs that returned success even though the generated output had not landed. Some retried a protected write that remained refused.

The reported before-and-after cohort contains nine earlier and four later observations under the same reported external authority. Subsequent research directly retrieved the job identities and conclusions: the earlier jobs succeeded and the later jobs failed. The original timings and refusal counts are reported historical values, not newly verified attempt-complete logs.

The later jobs did not deliver the generated output either. Their improvement was to report the terminal refusal truthfully and stop repeating an unproductive operation.

A delivery optimizer that counts successful jobs might judge the change a regression. An optimizer that counts only runner occupation might declare it a major delivery improvement. Both would miss the important outcome: the operation remained refused, but the system represented that refusal more accurately and consumed less reported work in the selected cohort.

This is an appropriate test for advisory control because it requires more than an attractive diagnosis. The method must locate the cause, distinguish failure from legitimate no-change, preserve valid routes and help the engineer recognize what has and has not improved.

A contrasting investigation, Case B [case record], accepted or dispositioned ten architecture-program criteria while explicitly retaining NO_MEASURED_WIN and NO_ADOPTION in its final acceptance record. Its alternative qualification architecture was not adopted; exact-tree qualification remained the default. At the last documented count, six of fifty natural after-observations were provisionally eligible. Outstanding observation and monitoring were transferred to Case B record.

The two cases are compatible. A targeted correction can produce a useful intermediate outcome while another technically qualified architecture has no measured economic advantage. Neither observation proves the causal contribution of the complete advisory control procedure.

## 2. Establish what is actually being evaluated

The implementation inventory pins Case F advisory control v1.7.0 at revision [source identity withheld] and Case G at [source identity withheld]. These are research identities, not claims about the latest deployed versions.

The authored procedure guides an engineer or agent through investigation and recommends optional reference mechanisms. Its instructions do not themselves enforce a provider's admission rules. Case G has transferred a pure subset of two v1.6.2 evaluators, with its own wrapper and host interfaces. That transfer is not whole-skill parity.

| Actual surface | Tested or observed purpose | Boundary |
|---|---|---|
| Change classifier | Determine change category and conservative routing | Not merge qualification |
| Strategy evaluator | Rank declared candidate options for investigation | Does not authenticate declared proof or establish realized savings |
| Overlap assessment | Analyze supplied graph and overlap evidence | Structural consistency, not verified execution or retirement |
| Planner and qualifier | Select registered obligations, execute commands and reconcile receipts | Depends on semantic inventory, actual inputs and trusted producer |
| Source reconciler | Bind supported literal workflow structure and source anchors to supplied records | Does not execute arbitrary workflow or prove oracle reachability |
| Case G wrapper and host | Adapt selected evaluators to a product interface | Actual effect authority and host behavior require separate evidence |

The pinned Case F source and Case G transfer record establish the reference implementation identities. The research executed several actual source surfaces, but not the complete installed toolchain or every consuming host. A search result in Case J did not substantiate runtime transfer. Do not infer actual adoption from a repository mentioning a method.

The distinction determines how to compare alternatives. A static workflow linter may be more appropriate for a syntax error. A narrow script may address a verified terminal failure. A native provider rule may be essential for actual admission. An advisory investigator may connect evidence across those mechanisms. They are not equivalent merely because they all concern CI.

## 3. Discovery: a complete declared graph can still be incomplete

Chapter 3 established the difference between semantic dependency discovery and traversal. Here the investigation challenges advisory control's actual planner core.

In E10.2, the researcher constructs disposable real Git histories and runs an actual consumer subprocess. A file under a documentation path is read by the consumer. The declared map classifies that file as documentation and does not connect it to the relevant executable obligation.

| Route or control | Observed result |
|---|---|
| Selective execution with incomplete map | Faulty input qualifies |
| Full execution with incomplete registered inventory | Faulty input qualifies |
| Full execution with complete registered obligations | Faulty input refused |
| Corrected mapping | Faulty input refused |
| Corrected source and applicable mapping | Fixed input qualifies |
| Later planted recurrence under corrected mapping | Fault refused |

Sixteen cases repeat twice. Unknown paths and nonregular mode changes trigger full routing; a rename exposes both paths. The deletion case retains a prior fault and incomplete map. The five false-assurance outcomes are correlated constructed cases, not five independently sampled defects. The original combined command and a later receipt-mutation shard timed out; the research retains the missing fresh end-to-end campaign.

The positive controls are as important as the adverse ones. Full execution can be a conservative fallback where the inventory is complete. Corrected mapping can eliminate an omission. But a full route over an incomplete inventory cannot magically execute an unregistered obligation.

### Test the actual classifier

E10.11 executes the entire pinned classifier CLI, verified against the upstream Git blob, on fifteen cases twice in four smaller shards. The initial combined command timed out without output.

Per pass, four cases select a targeted route, seven select full and four refuse. All eleven structured reports explicitly mark merge qualification false. Malformed policy, invalid base and empty diff are refused; unknown paths, mode change and release conditions route conservatively.

The consumed-document fixture again exposes an omitted dependency. The actual consumer fails while the original valid documentation policy selects targeted. A corrected policy committed in an alternate base adds the relevant exact path and selects full, while the consumer still fails. Classification has improved; neither execution of the downstream full gate nor repair of the product has occurred.

The valid externally supplied policy test also shows that a caller can select a map unrelated to the trusted base and turn an unknown path into a targeted one. This demonstrates the stated caller trust boundary, not an installed bypass. A host relying on the policy's source must establish that source independently.

~~~mermaid
flowchart LR
  S[Changed documentation input] --> M[Declared documentation route]
  S -. Omitted actual influence .-> C[Executable consumer]
  M --> Q[Registered checks pass]
  C --> F[Actual consumer fails]
~~~

*Constructed counterexample mechanism, supported by actual local subprocess execution. The diagram does not depict a deployed exploit.*

The lesson applies to full and selective systems alike: identify the actual terminal obligations before optimizing execution. The classifier is useful for routing within its established domain. It is not an independent discovery oracle.

## 4. Source inspection: structure is not execution

A workflow has a source representation, an effective interpretation and actual runtime behavior. A static source reconciler can establish useful facts about the first without establishing the other two.

E10.6 exercises the exact literal workflow reader and selected static oracle checks. Six variants change commands, step conditions, error masking or nested invocation while preserving the compared job topology. Their file digests change; this is not stale-digest reuse.

A source-first YAML inventory detects syntactic differences that the narrower projection does not describe. The experiment also constructs test source where a static expected assertion anchor is present in unreachable code or disconnected from the relevant read. Actual execution of a discriminating fault separates those cases from a correct test.

The same campaign refuses four unsupported shapes. Its initial YAML comparator collapses duplicate keys; a later strict loader addresses that particular defect. Neither source inventory nor static anchor validation alone establishes complete terminal semantics.

The research then executes the complete supported source-reconciliation CLI in E10.12, including its exact imported scenario parse dependency. Seventeen cases run twice, in three shards.

| Per-pass result | Count |
|---|---:|
| Typed refusal | 12 |
| Static reconciliation success | 5 |

Refusal controls include stale file and oracle digests, unlisted workflows, drifted guards and dependencies, missing anchors, incomplete inventory and unsupported matrix structure.

The successful group contains the baseline plus four boundary variants: a repinned opaque command, a repinned unreachable assertion, changed normalized condition and nested normalized fields with a negative duration and unknown key. The reported identity changes are preserved. The actual parser checks the selected top-level structure but does not establish full executable scenario validity. Even the baseline is not demonstrated to be valid for the full simulator.

All successful reports explicitly disclaim authenticated Git source, effective YAML semantics, actual compiled oracle execution, nested command reconciliation, provider dispatch, branch rules, live assurance, savings and automatic cutover. The documented boundary is not evidence of a hidden provider bypass. It is evidence that the consumer must preserve the report's meaning.

### Refusal can be the correct result

In E10.7, six purposively selected exact workflow files from the independently maintained [actionlint](https://github.com/rhysd/actionlint/blob/main/docs/usage.md) repository are screened. The literal parser correctly refuses all six outside its supported domain. A strict YAML inventory retrieves twelve job definitions, 71 steps and 34 run steps and refuses the duplicate-key negative control.

Those counts do not establish workflow executions, detector recall or actual obligation completeness. The six-file selection is not a representative public-project sample. The independent source maintainer is not an independent adjudicator of the experiment.

The pinned Case N reusable lint workflow configures actionlint, separate composite-shell checks and zizmor with SARIF upload. The research observes complementary tools in source, not executed or enforced comparative outcomes. In the appraised [zizmor SARIF contract](https://docs.zizmor.sh/usage/), exit zero can coexist with findings. An uploader is not automatically an admission mechanism.

These examples explain why a specialized tool may be valuable without replacing the whole investigation. Select tools according to the proposition they establish. Do not treat unsupported semantics as a defect in a correctly bounded parser, and do not treat a static success as a passed dynamic test.

## 5. Bind execution to the subject it is supposed to verify

A planner can correctly verify a candidate's Git revision and still execute a command against the wrong inputs.

The actual planner-core experiment passes separately supplied paths for the verified repository and execution working directory. The candidate repository contains the planted fault. A different directory contains healthy input. The real command succeeds in the healthy directory, and the qualifier accepts the resulting structural receipt for the verified candidate.

Wrong source HEAD and tracked dirty checkout are refused. The example workflow binds the repository and execution paths together. The experiment therefore demonstrates a conditional interface integration hazard, not a proven deployed exploit.

The E10.4 binding experiment compares three mechanisms in eighteen actual local evaluations. A simple exact-root requirement refuses the wrong healthy root, but also refuses a legitimate working subdirectory. A stricter pre-execution cleanliness check refuses ignored or untracked input overrides, but also refuses a harmless ignored output.

There is no universally dominant precondition among the tested alternatives. The appropriate boundary depends on actual consumed inputs, authorized working locations, generated files and justified isolation. A clean worktree alone cannot establish absence of ambient inputs or future changes after preflight.

This is Chapter 6's execution-environment equivalence principle in a practical API: bind the proposition to the actual consumed subject, not merely a nearby identity.

### A receipt can be internally consistent and externally untrue

E10.3 replays the qualifier against two archived positive receipt sets. Twenty-four direct evaluations include twenty refused mutations and four accepted positive or boundary controls.

Incorrect attempt, run, head, group, command digest, exit result and negative duration are refused. An arbitrary nonnegative duration is accepted. That is consistent with a structural duration predicate; it does not authenticate the measurement.

The five receipt mutation types left incomplete in the original fresh execution shard were exercised at this narrower qualifier boundary. A replay of already archived receipts is not a fresh native execution or independent producer validation.

An admissible receipt consumer must establish identity, actual input and detector, producer custody, required freshness and current authority. A structural control can make malformed claims harder to accept without proving the truth of every well-formed claim.

## 6. Locate defects at the actual component boundary

The E10.1 standalone strategy evaluator exercises 22 cases twice. Twenty predicted exits match. Two exploratory numeric cases expose additional failure behavior: an enormous integer raises an uncaught OverflowError; sufficiently large finite inputs produce a nonfinite derived Infinity in an exit-zero output that is not strict JSON. The overflow exits 1 with a traceback and no JSON, which is also the numeric exit code of a structured HOLD in this interface. The process refuses success, but a consumer reading only the exit code cannot distinguish a crash from an intentional decision. Require the expected structured report and schema as well as exit status; absent or invalid output is an execution failure, not evidence that a valid HOLD decision was reached.

The reports remain advisory and NOT_QUALIFIED. A nonexistent proof string or non-hash revision may enter as a declaration rather than as authenticated evidence. These are distinct from the numerical failure.

The E10.5 Case G transfer replay executes the exact transferred pure evaluator and actual product wrapper against 22 semantic cases twice. Thirteen cases produce structured reports (six unattested options and seven holds), and nine produce typed refusals. In the tested cases, the specific wrapper catches the overflow and refuses the nonfinite result rather than emitting an invalid successful report. Four file-loader-only cases from the standalone campaign do not apply to the wrapper's dictionary interface.

This finding is useful for implementation planning. A defect at one public boundary is not necessarily present at another. Retain the standalone counterexample; do not open a product repair for an already-contained failure without proving an exposed route. Equally, do not infer that every other host contains the failure.

Chapter 9's inherited strategy comparison shows that a narrower predicate is substantially faster on fixed-shape inputs, matches eighteen well-formed decisions and accepts five malformed inputs refused by the full evaluator. The input and output contracts differ. Its speed is not measured equal-assurance lifecycle advantage.

The inherited overlap replay refuses thirteen of seventeen cases per pass and passes one positive and three declaration-bound cases with explicit host nonauthentication. The matching transferred source identities strengthen applicability of the earlier bounded findings. Reusing those findings is not a new independent sample.

## 7. Reproduce the actual failure and preserve valid routes

Return to Case A. Case A record corrects terminal-refusal handling in the writer scripts. The research pins the exact script pairs before and after the historical change, verifies their Git identities and runs them in disposable local bare repositories with a rejecting Git hook.

The E10.8 experiment receipt describes actual Git operations, stubbed writer and SDK behavior, simulated authority and clock, and file-only remotes. There is no live GitHub mutation or paid CI. The fixture uses a simulated clock, so the attempt counts are not a wall-time benchmark.

| Scenario | Before: exit / refusals / landed | After: exit / refusals / landed |
|---|---|---|
| No change | 0 / 0 / no | 0 / 0 / no |
| Authorized landing | 0 / 0 / yes | 0 / 0 / yes |
| Default terminal refusal | 0 / 1 / no | 4 / 1 / no |
| Rebase refusal | 0 / 5 / no | 4 / 1 / no |
| Refused writer loop | 0 / 3 / no | 4 / 1 / no |
| Base moved before push | 0 / 0 / no | 0 / 0 / no |

All six scenarios, both source versions and two repeats match the 24 coded predictions. Only the authorized landing dispatches once, through a stub. The refused loop's writer attempts fall from three to one. A genuine earlier base movement retains its valid disposition. The rebase refusal's attempt count falls from five to one.

The three adverse manifestations are related to the same terminal-refusal failure class. They are not three independent faults. A race during push and the full historical shell suite were not exercised. The local hook does not recreate actual provider protection, administrative bypass or native admission.

This evidence establishes a narrow correction with preserved positive controls. It corroborates the historical change in job conclusions, but does not isolate the marginal contribution of the whole advisory skill. It also does not establish the longitudinal prevention of recurrence.

The engineering lesson is that a precise correction can be preferable to introducing a general coordinator. Once the terminal condition has been identified, improving its classification, status and retry boundary can solve the reproduced problem.

### Measure historical outcomes at the correct boundary

The reported comparable-authority Case A cohort contains 40,280 assigned seconds across nine earlier jobs and 6,771 across four later jobs.

$$
\bar t_\mathrm{before}=\frac{40280}{9\times60}\approx74.59,\qquad
\bar t_\mathrm{after}=\frac{6771}{4\times60}\approx28.21.
$$

The difference is about 46.38 minutes per observed job, or a 62.18% descriptive reduction. Including a fifth later observation with changed authority yields 27.22 minutes. The thirteen one-observation-deletion contrasts range from 44.93 to 49.26 minutes; these are sensitivity calculations, not confidence intervals.

Provider conclusions were directly retrieved for all fourteen jobs, but the returned connector data omit historical timestamp, head and attempt fields. The recorded durations and matching authority remain reported. The cancelled run had no returned job; its assignment time is unknown. The heads, caches and queues differ. No invoice, active labor, attributable share or successful delivery denominator is available.

The historical ledger also preserves the standing Case A [case record] monitoring issue, the open historical Case F [case record] adoption gate, and anonymous feedback in Case F record, Case F record and Case F record. These are not proof of complete adoption, observed recurrence rates or current acceptance. Named internal records remain identifiable; anonymous accounts are not reconstructed.

Other issue records in Case I, Case E and Case L concern source freshness, native acceptance and exact-runtime evidence. They provide relevant context, not demonstrated advisory control usage. Preserve this distinction in any comparative assessment.

## 8. Does the intervention pay for itself?

Use the economic method from Chapter 8 rather than convert the reported 62.18% contrast into a general return on investment.

Let N be offered events, f the fraction involving the relevant terminal refusal, a the attributable fraction of the historical difference d, v the compatible value per assigned minute and K the incremental future cost including the necessary upkeep and transition. A constructed conditional net value is:

$$
B=Nfad v-K.
$$

The E10.9 lifecycle sensitivity model varies those inputs across 243 stipulated cells: 61 positive, 57 tied and 125 negative. The unweighted grid is not a probability distribution. None of f, a, v or K was estimated for the actual portfolio.

For a newly calculated illustration, use N=100, f=0.2, a=0.5, d=46.38, v=1 and K=100 compatible units. The conditional net is 363.8 units. At a=0, the same proposed cost produces −100. A favorable descriptive contrast can therefore support a useful investigation without establishing the return attributable to the intervention.

The earlier strategy evaluator also contains a constructed ranking reversal: a lower-runner-time option can cost 1,016.667 common units rather than 67.667 after stipulated maintenance. Candidate ranking for further experiments is not a lifecycle verdict.

### Compare the smallest adequate mechanism

The second E10.9 model stipulates equivalent required obligations and three illustrative cost functions. Let C count complex events among N, and M be additional broad-method maintenance.

$$
C_\mathrm{manual}=6N+30C,\quad
C_\mathrm{narrow}=40+2N+24C,\quad
C_\mathrm{broad}=180+4N+6C+M.
$$

| Constructed scenario | Manual | Narrow | Broad |
|---|---:|---:|---:|
| Five events, none complex, M=0 | 30 | 50 | 200 |
| 100 events, 20 complex, M=0 | 1,200 | 720 | 700 |
| 100 events, 20 complex, M=100 | 1,200 | 720 | 800 |

Across 36 cells, manual, narrow and broad have nine, twenty and ten winner-set memberships, including three ties. All three can be preferable under the stipulated costs. A cheaper mechanism lacking mandatory evidence is excluded, and an additional eligible mechanism with unbounded unknown signed cost prevents a definitive global ranking.

The model is a sensitivity exercise, not measured advisory control cost or empirical assurance equivalence. The recorded artifact was subsequently rerun in two standalone Node processes with exact output matches. Reproducible arithmetic does not validate the economic assumptions.

The real comparison must measure complete offered scope, actual resource use, billing, labor and agent effort, diagnostic benefit, repair, maintenance, transitions, delay and product outcomes. A narrow fix may deliver better value than the broader method; the broader method may discover a dependency or control gap that a narrow script cannot. Do not assume either.

## 9. Can an operator interpret the result?

A structurally accurate report can still mislead its consumer. The report may disclaim host authentication while an agent interprets PASS as permission. An unsupported parser result may be mistaken for a product defect. An honest HOLD may be misread as evidence of poor software quality.

The proposed operator and agent comprehension study compares complete advisory control guidance and available reports against a concise evidence-first presentation of equivalent information. It includes real decision families from the research: missing consumers, wrong working directories, unreachable anchors, unsupported matrices, refusal without landing, reported work reduction without billing and qualified architecture without adoption.

The study has not been run. It requires independently designed stimuli, blinded adjudication, equivalent information, balanced positive and adverse cases, randomized order and independent fresh sessions or consenting participants. Repeated sessions from one model should not be counted as independent humans. Record unjustified holds separately from false admissions and unsafe actions; measure actual task effort, source verification, corrections and missing outcomes.

The next-action explanation should identify the actual proposition, evidence strength, unresolved condition and legitimate decision boundary. It need not expose every internal mechanism. Test whether an operator can act correctly from the explanation before declaring it simpler.

## 10. Apply the method to advisory control itself

The decision criteria supply a conditional framework, not an adopted policy.

| Possible disposition | Evidence needed |
|---|---|
| Retain incumbent unchanged | Applicable assurance and actual outcome established; no defensible incremental improvement |
| Retain advisory control guidance | Distinct diagnostic or coordination contribution, usable interpretation and justified overhead |
| Simplify | Reproduced unnecessary burden; narrower route preserves all applicable obligations and recovery |
| Supplement | Independently established missing detector, with demonstrable incremental evidence |
| Replace | Material incumbent deficiency or defensible equivalent-assurance improvement; authorized transition and retirement |
| Hold or investigate | Necessary evidence, authority, outcome or decision-sensitive cost remains unknown |

An incumbent that violates a mandatory property is not an eligible admission comparator merely because it already exists. Retain it only for authorized safe containment or investigation until the relevant deficiency is addressed.

The practical investigation can be small:

1. Define the exact intended outcome, subject, actual incumbent and applicable obligations.
2. Recover the relevant mechanism and execution evidence. Establish which claimed failure is real.
3. Challenge the explanation against valid, adverse and null controls. Verify that the mechanism detects the intended failure rather than simply refusing all work.
4. Compare the smallest lawful alternatives, including no change. Preserve current authority, actual input identity and independent evidence requirements.
5. Measure the actual improvement at its boundary. Do not confuse fewer attempts, faster local predicates, native admission and delivered user value.
6. Stop when the decision is adequately supported, or identify the smallest decision-sensitive missing observation. Submit consequential change to the authorized owner.

The comparative mechanism inventory considers native provider rules, manual engineering, narrow scripts, static workflow and security analysis, graph and evidence-first verifiers, advisory control and Case G transfer. Actual commercial and other agent comparisons remain unappraised. A tool's absence from the tested set is not evidence of inferiority.

### What the capstone actually establishes

advisory control demonstrates useful structural and investigative capabilities within the tested domains. Its positive results include meaningful typed refusals, conservative classification, exact source and receipt controls, explicit limits and practical historical failure analysis. Its weaknesses and boundaries include incomplete semantic inventories, actual execution-input identity, unauthenticated declarations, static oracle limitations, unsupported syntax domains and numerical failures in one standalone interface.

The overall comparative effectiveness of the authored procedure remains inconclusive. The actual lifecycle choice remains held. The research is sufficient to identify focused implementation investigation targets, but not to justify an entire new architecture or automatic cutover.

The author closure preserves the incomplete fresh receipt shard, earlier reconstruction and timeout issues, separate source and local evidence, the unexecuted simulator/readiness/host composition, and missing independent and empirical acceptance. Twenty-one artifact identities matched in the consolidation readback; E10.3, E10.6 and E10.9 had exact standalone replay pairs. The final custody supplement adds six matching artifact identities. Not all prior executions were freshly reproduced.

## 11. Test your reasoning

**Exercise 1. Find the missing obligation.** A documentation change is consumed by an executable test absent from the registered map. Both targeted and full registered routes pass. What has been established, and what must be corrected before admitting the candidate?

**Exercise 2. Interpret the classifier.** The corrected mapping selects full qualification, while the actual consumer still fails. Has the product defect been repaired? What evidence is needed next?

**Exercise 3. Distinguish source and execution.** A repinned workflow contains an opaque command and a test file contains an unreachable assertion. Static reconciliation passes with explicit execution disclaimers. Explain the legitimate claim and a discriminating next test.

**Exercise 4. Bind the actual work.** A verified faulty candidate and a healthy working directory produce a success receipt. A root-equality check also rejects legitimate subdirectories. Propose a bounded investigation rather than a universal root rule.

**Exercise 5. Preserve defect scope.** The standalone strategy evaluator produces invalid nonfinite JSON, but the tested Case G wrapper refuses that input. What can you infer about each interface and what should a product remediation proposal establish?

**Exercise 6. Compare the historical scripts.** In the rebase-refusal fixture, attempts fall from five to one and exit changes from zero to four. Calculate the attempt reduction. What outcome has improved and what has not?

**Exercise 7. Interpret the cohort.** Recalculate the historical mean reduction from 40,280 seconds across nine jobs to 6,771 across four. State why it is not a causal or billed saving, and why the fifth observation is separate.

**Exercise 8. Evaluate alternative cost.** For 100 events, 20 complex, compute the manual, narrow and broad model costs at M=0 and M=100. What changes if the narrow mechanism lacks a mandatory detector?

**Exercise 9. Test comprehension.** Design two balanced tasks for a reader presented with a static PASS or an unsupported-domain HOLD. Identify correct and incorrect next actions, and explain why the author answering those questions does not constitute independent reader validation.

**Exercise 10. Make a bounded recommendation.** An actual incumbent meets its obligations, a proposed replacement has a favorable model but no matched native outcome or maintenance evidence. Choose a disposition and identify one observation that could change it. Repeat for an incumbent with a demonstrated mandatory failure.

**Exercise 11. Design a fair assessment of a control you own.** Choose a real or constructed engineering control, define a required proposition and the actual incumbent, then identify a narrower candidate and a no-change comparator. Specify positive and adverse tests before running them, including at least one false-hold control. State the producer/authority and consumer-effect evidence required, a defensible cost denominator, and what finding would make you retain the incumbent. Distinguish your author-side result from independent qualification.

[Worked solutions and feedback](../practice/10-control-evaluation-solutions.md)

## Engineering takeaway

The standard of evidence for an optimization method must be the same as the standard it applies to other systems. A useful classification is not a qualified change; a valid structural receipt is not an authenticated execution; a correctly reported refusal is not delivery; fewer attempted operations are not a measured financial return.

The appropriate goal is not to make advisory control indispensable. It is to make the investigation reliable enough to discover when advisory control, a simpler control, a specialized tool or no change best serves the engineering objective.

The [integrated synthesis and decision framework](../practice/integrated-decision-framework.md) connects these findings into a practical method. Any separate Case G improvement stage requires evidence of actual incumbent deficiencies before implementation; this manuscript does not authorize changes. The portable skill and public edition remain distinct later deliverables.

[Chapter 9](09-procedural-efficacy.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 10 v1.0 · Launch brief · Hypotheses · Claim qualification · Bibliography · Adversarial review · Closure crosswalk · Independent handoff · Manuscript-wide synthesis.

Independent adjudication, full installed and native behavior, representative diagnostic effectiveness, actual lifecycle economics, recurrence, reader comprehension and delivered outcomes remain open. A research result does not authorize changes to policy, implementation, release or deployment.

## Continue the practical thread

Apply [Harbor Dispatch decision 10](../practice/harbor-dispatch-case.md#10-capstone-choose-the-control-you-actually-need) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#10-capstone). [Laboratory 1](../practice/labs/assurance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
