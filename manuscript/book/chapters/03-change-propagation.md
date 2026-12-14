# Chapter 3: Change Propagation and Evidence Invalidation
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** distinguish identity from applicability; trace the effects of a change through semantic dependencies; evaluate the completeness of a dependency model; decide when a receipt may be reused, replaced or held; and account for the discovery and maintenance costs of incremental qualification.

Chapter 2 examined when qualification should occur. Its conclusions depend on knowing which evidence remains applicable when a candidate, integration base or execution context changes. This chapter develops that question using the retained Chapter 03 research, its historical source comparisons and constructed experiments.

## 1. The identity that stayed the same

Consider the Case B compiler investigation documented in Case B record and Case B record. During the research, four pairs of historical manifests were compared. Their declared build, source and semantic identities remained equal. Nevertheless, twelve corresponding output blob pairs differed, and all twenty-four old and new file sizes matched the recorded manifest data.

This is not evidence of a cryptographic collision. Case B's build identifier deliberately expresses a particular source and semantic projection, while its specification separately records output hashes and manifest binding. The identity-contract audit and manifest comparison establish the distinction directly from pinned records. They do not establish an erroneous admission, native compiler reproduction or misuse of that identifier in production.

The example reveals an important engineering problem: an identity can be perfectly correct for its intended purpose while being insufficient for a different purpose.

If a downstream decision requires the exact output bytes, a key defined over source and semantic inputs cannot automatically substitute for an output digest. If the decision requires an authorized origin, byte identity alone cannot establish that origin. If the decision requires suitability for a particular execution environment, neither identifier supplies the necessary behavioral evidence by itself.

The question is therefore not simply whether something changed. It is which proposition the existing evidence supports, which inputs and conditions matter to that proposition, and whether those conditions still hold.

## 2. What an evidence receipt actually means

A receipt records something that happened or was asserted during a verification activity. Its applicability is a separate judgment.

Suppose a verifier established that a particular artifact satisfied an obligation under a specified target, oracle and authority. That historical result need not become false when the software changes. It may remain an accurate description of the earlier event while becoming irrelevant to the current admission decision.

The following distinctions provide a vocabulary for that judgment.

| Identity or observation | What it can establish | What it cannot establish alone |
|---|---|---|
| Source revision | Identity of tracked source | Actual resolved external inputs or execution |
| Integration tree | Tracked content and modes | Toolchain, environment or current authority |
| Build or cache key | Equality of the declared input projection | Completeness of that projection or output equality |
| Artifact digest | Identity of artifact bytes | Provenance, correctness or target suitability |
| Execution attempt | Which recorded execution or attempt is referenced | Whether every required detector ran freshly |
| Passing suite | Outcomes of the configured checks | Missing obligations or an independent guarantee of correctness |

For a consequential decision, identify the proposition, subject, detector and oracle, relevant inputs and environment, execution attempt, producer, evidence integrity and authority. Include validity and revocation conditions where they apply. These are conceptual fields, not a requirement to introduce a new receipt format for every repository.

A cache restore is a useful example. It may make dependencies or outputs available without rebuilding them, but it is not a verification verdict. A partial-key match may intentionally restore related rather than exact state. Its use still depends on the tool's contract and the checks that follow.

Similarly, an attestation can help verify a specified statement about a subject and its producer. It cannot establish a property absent from that statement. [SLSA v1.2 provenance and verification](https://slsa.dev/spec/v1.2/) and [GitHub's artifact attestation documentation](https://docs.github.com/en/actions/concepts/security/artifact-attestations) provide distinct contract mechanisms. They are not comprehensive substitutes for applicable qualification. The original bibliography records the scope of prior appraisal, including caching and freshness contracts.

The practical rule is to read an evidence record as a bounded proposition rather than a reusable token of confidence.

## 3. Trace the change through the system

A changed-file list is a starting point for impact analysis. It is not necessarily the boundary of the effect.

A source file may generate an artifact. A schema may change the interpretation of an unchanged file. A toolchain update may alter generated bytes without a consumer-source edit. A configuration option may select a different source, a plugin list may introduce a new input, and an absent file may influence fallback behavior. A test oracle or a governing policy may change without altering the product itself.

To reason about these relationships, represent upstream inputs and their consumers as a directed graph. Nodes can include source, generated outputs, toolchains, configuration, execution targets, tests, oracles, policy and required propositions.

$$
G=(V,E),\qquad A_G(D)=\operatorname{Reach}_G(D)
$$

Here D is the set of changed nodes, and the reachability set includes the changed nodes and every node reachable along an upstream-to-consumer path. It describes potential influence, not automatically observed output difference or required rerun.

If the declared graph contains every true influence edge, then every true path from a changed node is also a path in the declared graph:

$$
E_\mathrm{true}\subseteq E_\mathrm{declared}
\quad\Rightarrow\quad
A_{G_\mathrm{true}}(D)\subseteq A_{G_\mathrm{declared}}(D).
$$

This is a conditional mathematical result. It establishes why a conservative supergraph can contain the potential affected set. It does not establish that the graph is complete. A perfectly implemented traversal of an incomplete graph can return a dangerously incomplete answer.

Consider the following independently constructed instructional example. A schema produces a generated client, which is consumed by packaging and contract verification. A target ABI also influences packaging. A documentation guide is normally independent, but a generator reads a configuration value from it.

~~~mermaid
flowchart LR
    S[Schema] --> G[Generator]
    D[Guide containing configuration] --> G
    G --> C[Generated client]
    C --> P[Package]
    C --> T[Contract verifier]
    A[Target ABI] --> P
    O[Test oracle] --> T
    P --> R[Package verification]
    T --> Q[Qualification evidence]
    R --> Q
~~~

If the edge from the guide to the generator is missing, a guide-only change may appear independent of every executable obligation. A file classifier and a graph traversal can both behave exactly as designed and still miss the actual producer dependency.

Conversely, if the guide is genuinely independent, treating every documentation change as a package change may produce unnecessary work. The objective is not to add every conceivable edge. It is to establish adequate coverage of relevant influence for the specified reachable contexts and obligations, while preserving a conservative response when coverage is unknown.

There are three distinct questions:

- Could a change influence this downstream property?
- Did the relevant output or context actually change?
- Does the previous evidence still establish the required proposition?

An unchanged generated output can permit a downstream cutoff if the output is the entire relevant input and the downstream environment, oracle and authority remain applicable. It does not independently prove that the generator was correct or that a required provenance obligation survives. A changed input does not necessarily change every output. A changed output does not necessarily invalidate every unrelated receipt.

Cycles can be handled for reachability by using a visited set or condensing strongly connected components. That does not establish that a cyclic generation or verification process terminates. Execution requires its own valid ordering, fixed-point conditions or safe refusal.

## 4. A hidden consumer in an apparently harmless change

The research returned to the historical Case B documentation classification mechanism associated with Case B record. It used actual classifier and external-reader detection excerpts from [case record] in temporary Git histories.

The inventory-reader replay tested eighteen controls twice. Three constructed cases demonstrate the distinction between the visible changed file and the actual downstream effect:

| Constructed reader | Candidate change | Scoped scanner | Actual fixture producer |
|---|---|---|---|
| Python literal-path read | Guide contents | No finding | Output changed |
| Python computed-path read | Guide contents | No finding | Output changed |
| Shell read | Guide contents | No finding | Output changed |

Each reader was already present and unchanged between the base and candidate. Only the guide changed. The producer was separately executed and its before-and-after output digests differed.

The same experiment also retained favorable controls. A newly added reader correctly caused full routing. Invalid guide inventory changes, mode changes and case collisions were refused; ordinary guide edits and an added guide with the exact inventory row were accepted within the tested scope. Some lexical references produced conservative findings even when unrelated to the relevant output.

This is a concrete limitation of the selected classifier and reader-scan excerpts, not an established escape through the historical repository's complete admission gate. The complete checker, all other qualification jobs and native Rust execution were not exercised. No claim is made that the actual historical repository contained these synthetic readers.

The lesson is broader than documentation routing. A static scanner observes the relationships expressible in its supported language and matching rules. A declared dependency inventory records the relationships someone has identified. A dynamic trace observes accesses in the execution it captures. None of these automatically proves complete future semantic coverage.

The raw replay retains the exact fixture histories, route, scanner findings and observed output identities. This permits review of the counterexample without overstating its applicability.

## 5. Discover dependencies rather than merely traverse them

A second constructed dependency-discovery experiment separates these mechanisms. It uses two fixture contexts, CPU and GPU, with eighteen mutations in each. Three actual deterministic fixture functions produce a package, a proof-like derived output and documentation. A fresh evaluation supplies the reference output for each mutation.

The fixture package depends on a selector, source, ABI, SDK, generator, plugin membership and optional-file existence. The experiment compares policies by reusing prior outputs for tasks they do not select, then comparing the results with fresh output.

| Policy | Stale scenarios /36 | Task recomputations | Virtual reads |
|---|---:|---:|---:|
| Full recomputation | 0 | 108 | 402 |
| Literal static scanner | 8 | 34 | 156 |
| Declared map | 8 | 38 | 172 |
| CPU trace reused without context binding | 1 | 52 | 246 |
| Context trace, value reads only | 6 | 38 | 172 |
| Complete context-bound fixture trace | 0 | 54 | 256 |
| Union of both known contexts | 0 | 58 | 276 |

The experiment shows why a trace learned in one context may miss an input selected only in another. It also demonstrates that dependency observation cannot be limited to reading existing values.

Suppose an optional configuration file is absent during a training execution. A later change creates that file. If the program's fallback behavior depends on its existence, the absence itself was an input condition. Recording only successfully read values misses it. Similarly, listing a plugin directory creates a dependency on its membership, not just on the contents of the files already present.

The complete context-bound fixture trace captures value, existence and membership operations, including selectors. In this finite model it matches fresh output for every mutation. The two-context union also matches, but selects more work because it contains dependencies of both known contexts. Neither result establishes completeness in an arbitrary operating system, unseen context or concurrent environment.

The fixture's read wrapper refuses undeclared access during execution. When a new plugin expands the dependency set, an execution with the old allowlist can be blocked. That is a useful containment outcome, not successful qualification. The input inventory must be rediscovered or corrected under legitimate authority before proceeding.

Actual OS tracing, concurrency, nondeterminism and ambient inputs were not modeled. The 252 comparisons are same-author constructed cases. Output equality is the evaluation criterion, not complete assurance equivalence. Stored experiment results preserve the other measures and limits.

[Fan et al. (2020)](https://doi.org/10.1145/3395363.3397388) investigate dependency errors in build scripts using a graph that incorporates declared relationships and dependencies observed during execution. Their evaluation of VeriBuild across 42 open-source projects provides empirical context for checking the graph itself rather than assuming its correctness. This is not proof that the finite fixture above implements VeriBuild or captures every dependency of a real pipeline, including unseen contexts or authority conditions.

### Challenge the graph itself

The graph invalidation experiment evaluates five strategies across twenty-four constructed scenarios. It also removes individual edges to test whether changes can propagate to missed obligations.

| Strategy | Unsafe scenarios | Over-invalidated obligations | Synthetic occupancy |
|---|---:|---:|---:|
| Guarded full | 0 | 43 | 872 |
| Path classification | 15 | 11 | 288 |
| Incomplete declared graph | 13 | 0 | 310 |
| Conservative graph | 0 | 2 | 624 |
| Identity-aware graph | 0 | 0 | 610 |

The full, conservative and identity-aware treatments all hold three cases where the supplied authority, input or oracle conditions make adequate verification unavailable. Their lower unsafe counts do not establish real production error rates. The scenario expectations, costs and relevant graph are authored fixtures.

In 350 edge deletion/change combinations, 37 miss an obligation, involving 24 distinct omitted edges. These are combinations from one model, not independent historical incidents. The results demonstrate the need to test dependency discovery and omission handling separately from reachability.

The path and incomplete declared treatments consume fewer synthetic units partly because they omit necessary work. They are not eligible economic alternatives at equal mandatory assurance. Even the guarded treatments depend on correct input and oracle assumptions. Their fixture results do not prove the completeness of any real repository's graph.

## 6. When the source stays unchanged but its context changes

The Case A SDK transition illustrates another applicability boundary. The historical custody report, failed run and later successful diagnostic run document a producer-context transition. Unchanged consumer source does not imply unchanged SDK, generated artifacts or measurement semantics.

The later Case A [case record] transition evidence used a narrow measurement bridge. It constrained PR and base identity, seed ancestry, image and lock identities, and a fresh strict baseline digest. It did not waive fresh mandatory candidate generation or reuse a proof verdict across different SDKs.

The exact historical predicate replay exercised the source against real temporary Git objects and synthetic provider fields. Thirty-seven corrected controls matched twice. An earlier 35-of-36 fixture result is retained: the wrong-base case accidentally made both SDK images equal, exercising the ordinary route rather than the special transition. Corrected tests separated those cases.

This is a useful lesson about testing the test. A negative control does not challenge the intended predicate if its inputs bypass that predicate for a different reason.

The historical paired measurement jobs in Case A record occupied 775 seconds each, followed by a seven-second comparison. The sum is 1,557 job-seconds, while the observed first-start-to-last-end envelope is 785 seconds. These are direct recorded job intervals, not an invoice or an avoided-cost estimate. Detailed archive verification and frontier equivalence remain historical reported claims, not newly reproduced native outcomes.

An equivalence bridge is valuable only for the proposition it establishes. Here it supports comparing measurements under specifically constrained transition conditions. It is not proof that every earlier verification result survives the SDK change.

Two Case E investigations add complementary examples. Case E record reports a clean-host DLL failure and subsequent recovery using the same binary under a different environment. Historical asset digest and size were directly matched; native Windows execution and archive-byte verification were not repeated. Case E record has pinned source and test evidence of an unsupported fallback that the old oracle affirmed, followed by explicit rejection in the corrected source. Native Rust execution remains unestablished. See the source comparison.

These cases explain why full re-execution alone is not a universal remedy. Repeating the same inadequate oracle may affirm the same incorrect behavior. Re-executing against a different unverified context may answer a different question. Chapter 6 will develop environment equivalence in greater detail.

## 7. Freshness, trust and execution attempts

A receipt has several distinct temporal properties: the time of the observed event, the period during which its bytes remain available, the semantic validity of its proposition, current trust in its producer, and current authorization to rely on it.

An old fact need not be false. A still-available artifact need not remain applicable. A provider's retention expiry is not automatically semantic expiry, and deleting a record from an online service does not invalidate every offline copy. A signature that was valid when issued may be insufficient under a changed trust policy.

The historical Case B Case B record demonstrates a related identity problem. The same run and head have a failed first attempt and successful second attempt.

| Attempt | Successful job records | Skipped | Failed |
|---|---:|---:|---:|
| 1 | 94 | 4 | 2 |
| 2 | 97 | 3 | 0 |

The attempt ledger contains one hundred distinct returned job records for each attempt. Three negative timestamp intervals in the second attempt remain recorded as anomalies, not clamped into valid durations. Returned attempt projections may include prior results; the inventory does not establish that every job ran anew. Receipt archive payloads were not independently downloaded.

A run identifier alone cannot distinguish the two outcomes. An attempt-aware accounting and evidence consumer must establish which execution or composition is actually referenced.

The source-bound Case P comparison supplies the converse identity problem: adjacent revisions have identical workflow blobs and all 23 job names match, while two Rust source/test leaves changed. The documentation job statically invokes workspace Rust documentation generation, including private items and warning enforcement. Identical configuration is not identical verification input. Neither the sampled job records nor the static trace establishes complete dependency closure or safe reuse. Use them to identify questions for the applicability decision, not to authorize it.

### Decide whether to reuse, rerun or hold

The temporal applicability experiment compares six policies across thirty-four constructed cases.

| Policy | Unsafe decisions | Unnecessary reruns | Matches expected action |
|---|---:|---:|---:|
| Source only | 30 | 0 | 4/34 |
| Tree and green status | 30 | 0 | 4/34 |
| Subject and signature | 28 | 0 | 6/34 |
| Fixed time to live | 28 | 0 | 6/34 |
| Guarded full | 0 | 3 | 31/34 |
| Scoped temporal predicate | 0 | 0 | 34/34 |

Unsafe includes reusing where fresh evidence is required or proceeding where hold is required. The expected actions and trust flags are supplied by the same author; cryptographic authentication, current policy verification and actual revocation lookup are not performed. These are not error rates for real signing, caching or verification products.

The important distinction is between missing applicable evidence that a valid rerun can repair, and missing conditions that rerunning cannot repair. If an input is unavailable, the oracle is inadequate or the issuer is no longer trusted, a new execution using the same inadequate conditions may not help.

Freshness monitoring has a cost of its own. In the constructed polling model, revocation occurs uniformly among p discrete phases and each poll succeeds immediately. Detection delay takes values one through p. Its mean is (p+1)/2 and its maximum p. For a continuous uniform phase the mean is p/2. Failed polling can remove the bound unless a stale-age limit or another effective control intervenes. These are timing relationships, not a universal revocation interval.

Case G [case record] and the pinned advisory/staged source contrast in the identity audit provide an internal example of scope and freshness rechecking. The staged code is not evidence of live authorization. The anonymous historical consumer must remain anonymous, as must the external account in Case F [case record].

### Challenge input identity during execution

A separate [mutable-input experiment](../reference/03-input-consumption-binding.md) extends the dependency question to the time between validation and consumption. In fifteen constructed local trials, equal pre/post bytes did not exclude an intervening A-B-A mutation. Capturing and consuming the same immutable byte string eliminated incorrect attribution to the pinned input in all five snapshot controls, but three accepted snapshot outputs were stale relative to the final live file. These are distinct propositions. A snapshot is not an authorization or freshness guarantee, nor is a sequence of file reads automatically an atomic snapshot. The supplement preserves every schedule, result, source contract and reproducible test.

A second constructed experiment in the same supplement extends the question to two files that are valid only together. Checking that nothing changed between a first and last observation admitted a half-written state and an A-B-A change, two of three mixed states that plain sequential reading admitted. A producer-written manifest with content digests held every mixed state in the fixture; checking labels alone, it let through a change that kept the label, in a schedule added after the registered run. Every mechanism admitted at least one input that was stale by the time the decision was used. Consumed identity, coherence across files and freshness at admission are three separate propositions.

## 8. Dependency-aware qualification has a cost

A selective strategy must pay for discovering dependencies, maintaining the model, evaluating applicability, collecting and verifying receipts, handling holds and repairing incorrect decisions.

Consider a constructed comparison in one common cost unit, over N comparable offered events. Suppose full qualification costs f per event, the scoped route costs t per event in necessary execution, and its per-event discovery/decision and verification overhead is d. Let M represent additional fixed maintenance and acquisition costs over the chosen horizon. Holding other costs equal only for this illustration:

$$
C_\mathrm{full}=Nf,\qquad
C_\mathrm{scoped}=M+N(t+d)
$$

The scoped route has lower modeled cost precisely when:

$$
N(f-t-d)>M.
$$

If the per-event difference is nonpositive and M is nonnegative, increasing demand cannot make the scoped route strictly cheaper in this simplified model. If the difference is positive, the break-even threshold depends on M. Equality is a tie, not a demonstrated benefit. Real comparisons must include non-common review, custody, invalidation, coordination, recovery, delay and consequences without double counting.

For illustration, if full execution costs ten units, scoped execution four, decision overhead two, and fixed costs eighty, twenty comparable events reach equal modeled cost. At twenty-five events, full costs 250 and scoped costs 230. If decision overhead increases to six, the scoped route never recovers its fixed costs under these assumptions. These are newly constructed teaching numbers, not research measurements.

The original discovery experiment similarly evaluated twenty-seven stipulated cost configurations. Six favored full recomputation over the context-bound trace despite its lower task and virtual read counts. No actual graph maintenance labor, native tracing overhead, billing or matched delivery lead time was measured.

Published work provides supporting context. [Build Systems à la Carte](https://doi.org/10.1145/3236774) distinguishes scheduling from rebuilding and explains correctness relative to task semantics. [Bezemer and colleagues](https://rebels.cs.uwaterloo.ca/journalpaper/2017/03/07/an-empirical-study-of-unspecified-dependencies-in-make-based-build-systems.html) report unspecified dependencies in four Make-based projects; not every observed relationship was an actionable defect. [Riker](https://www.usenix.org/conference/atc22/presentation/curtsinger) reports incremental build benefits under its model, alongside initial overhead and unfavorable no-op and parallel results. Its correctness claim concerns specified full-build behavior, not independent delivery assurance.

The [Ekstazi study](https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf) reports mean end-to-end time reductions of 32% across 615 buildable revisions of 32 Java projects, 54% in long suites, and slower results in six short-suite projects. These reported test-selection results depend on workload and study exclusions; they are not a general CI cost reduction.

[Regression Test Selection at Scale](https://research.google/pubs/regression-test-selection-at-scale-4/) examines selected confirmed breaking commits. Its reported candidate generation captures 86% of failing tests; a selection of 2,000 tests catches 40% of breaking commits in the evaluated population. The denominators differ. Do not multiply them or treat test count as cost. The result supports studying early presubmit screening, not substituting it for equal mandatory qualification. The retained literature appraisal records method and transfer limitations.

## 9. Apply the method: evaluate an evidence-reuse proposal

Begin with a single intended admission decision and a particular receipt. Use the current authorized subject and read-only evidence. Where an experiment is needed, use a disposable local fixture unless further authority has been obtained.

1. Identify the exact proposition and mandatory procedure. Establish what the previous result says, which subject and attempt it refers to and what current authority requires.
2. Record the change, including integration base, generated outputs, selectors, environment, oracle, policy and trust conditions. Do not restrict the assessment to modified tracked paths.
3. Discover and challenge the relevant dependency closure. Use appropriate declared, static or observed relationships; test omitted consumers, optional-file existence, context switches and positive independent changes. A conservative superset may suffice where its coverage is justified.
4. Determine actual equivalence for each affected proposition. Output equality may support a bounded cutoff, but provenance, independent verification or environment requirements may remain.
5. Check receipt custody, attempt identity, freshness and current authority. Preserve uncertainty instead of interpreting absence as a valid observation.
6. Compare eligible actions and prefer a narrow adequate action only where the evidence and uncertainty justify it. Reuse applicable evidence only when the applicable authority permits it; obtain fresh evidence for invalidated propositions; hold where a mandatory condition cannot be established. Verify the new outcome before admission.

The useful result is not a universal graph or a maximum reuse percentage. It is a defensible explanation of which obligations are unchanged, which need new evidence, which remain unresolved, and why.

When measuring benefits, record the entire cost of the decision mechanism, including the false blocks and corrections it creates. A simple full route may be preferable for small or frequently changing systems. An incremental route may be worthwhile where its coverage and maintenance burden are demonstrated. Both require actual applicable assurance and legitimate authority.

Never place raw secrets in a shared graph or receipt. Where a protected configuration identity matters, use an authorized identifier or appropriately protected keyed representation. A public low-entropy secret fingerprint may itself disclose sensitive information. The research does not prescribe a specific secret or trust infrastructure.

## 10. Test your reasoning

**Exercise 1. Identify the proposition.** Two manifests have equal source and build identifiers but different output hashes. What may be concluded? What additional evidence would justify reusing a previous downstream package verdict?

**Exercise 2. Trace a hidden dependency.** In the instructional graph, a guide changes a configuration value consumed by the generator. List the downstream nodes that may be affected. Explain why adding the missing edge does not automatically prove every other edge is complete.

**Exercise 3. Discover absence and membership.** A plugin was absent when a dependency trace was collected. The plugin directory now contains a new member. What should happen if a rerun under the old allowlist refuses access? Is that a passed qualification?

**Exercise 4. Interpret SDK equivalence.** A historical bridge compares old and new baseline measurements and succeeds. Explain why this does not automatically establish that a candidate proof verdict generated by the old SDK applies to the new SDK.

**Exercise 5. Interpret attempt and freshness.** A run at the same head failed in attempt one and passed in attempt two. An artifact remains available, but trust in its producer is unresolved. Identify which evidence must be established before reliance and explain why another run under the same untrusted producer may be insufficient.

**Exercise 6. Compare incremental costs.** In the illustrative model, f=10, t=4, d=2 and M=80. At what workload do costs tie? Which route costs less at 15 and 25 events? How does the answer change if d rises to six?

**Exercise 7. Challenge the discovery evidence.** A complete context-bound trace matches all 36 fresh fixture outputs, with 54 task recomputations rather than 108. State the legitimate conclusion and identify at least three reasons it does not establish native assurance equivalence or a 50% cost saving.

**Exercise 8. Handle delayed revocation.** Under the discrete successful-polling model, p=10 time units. Calculate the mean and maximum detection delay. What changes if polling fails without a stale-age limit?

**Exercise 9. Bind two related files.** A task reads a configuration file and a schema that must come from the same release. A colleague proposes hashing both files before and after the task and admitting the result when nothing changed. Using the two-file experiment in the supplement, name two states this admits that it should not, and describe what a producer-written manifest must contain to hold them. What remains unchecked even then?

[Worked solutions and feedback](../practice/03-invalidation-solutions.md)

## Engineering takeaway

A change invalidates evidence when it breaks a condition needed for the proposition to remain applicable. That determination depends on the actual subject, semantic dependency closure, context, oracle, attempt, producer and authority. Correct graph traversal is not a substitute for complete discovery. Full re-execution can repair some missing evidence, but cannot manufacture a correct oracle or legitimate authority.

In Chapter 4, we will examine how these validity and coordination constraints interact with increasing candidate arrival rates. Faster implementation can amplify downstream work and invalidate speculative evidence, but it can also be useful when the delivery system has the necessary capacity.

[Chapter 4: Agentic development saturation](04-agentic-development-saturation.md) · Full research · [Chapter 2](02-qualification-cadence.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 03 v0.7 · Claim register · Historical cases · Bibliography · Adversarial review · Native validation handoff.

The research does not establish independent oracle or reviewer acceptance, full historical native fault/fix execution, complete artifact payload verification, actual discovery and maintenance cost or matched equivalent-assurance lifecycle delivery. The instructional examples do not close those gaps. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 3](../practice/harbor-dispatch-case.md#3-invalidation-decide-which-receipts-survive) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#3-invalidation). [Laboratory 1](../practice/labs/assurance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
