# Chapter 3: Change Propagation and Evidence Invalidation

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Qualified human technical and editorial review required before final publication; final publication not authorized.*

*Evidence note: the reported chapter experiments cannot be reproduced from the supplied materials. Worked calculations and separate instructional laboratories can be checked directly.*

**What you will learn:** distinguish identity from applicability; trace the effects of a change through semantic dependencies; evaluate the completeness of a dependency model; decide when a receipt may be reused, replaced or held; and account for the discovery and maintenance costs of incremental qualification.

Chapter 2 examined when qualification should occur. Its conclusions depend on knowing which evidence remains applicable when a candidate, integration base or execution context changes. This chapter develops that question through constructed scenarios, reported experiments and analytical models.

## 1. The identity that stayed the same

Consider two constructed manifests with the same source-projection identity but different output digests.

The stipulated difference is not evidence of a cryptographic collision. A source-projection key and an output digest answer different questions. This example does not describe an observed production admission.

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

An attestation can help verify a specified statement about a subject and its producer. It cannot establish a property absent from that statement. [SLSA v1.2 provenance and verification](https://slsa.dev/spec/v1.2/) and [GitHub’s artifact attestation documentation](https://docs.github.com/en/actions/concepts/security/artifact-attestations) provide distinct contract mechanisms. They are not comprehensive substitutes for applicable qualification.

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

Consider the following independently constructed instructional example. A schema produces a generated client, which is consumed by packaging and contract verification. A target interface contract also influences packaging. A documentation guide is normally independent, but a generator reads a configuration value from it.

~~~mermaid
flowchart LR
    S[Schema] --> G[Generator]
    D[Guide containing configuration] --> G
    G --> C[Generated client]
    C --> P[Package]
    C --> T[Contract verifier]
    A[Target interface contract] --> P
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

The research investigated historical documentation classification and reader-detection predicates in disposable version-control histories. Constructed cases planted unchanged readers of a modified guide. The scoped scan missed these dependencies, while separately executed fixture producers changed their outputs.

Favorable controls were retained: some relevant new readers and invalid inventory changes caused conservative full routing or refusal; legitimate guide-only changes were accepted within the tested scope. Some unrelated lexical references also caused conservative findings.

This is a bounded counterexample to the inspected predicates, not an established escape through the historical repository’s complete admission gate. The complete checker, other qualification jobs and native execution were not exercised. The planted readers are not claimed to exist in the historical system. Exact source, reader implementations, case counts and output identities are withheld.

The lesson is broader than documentation routing. A static scanner observes the relationships expressible in its supported language and matching rules. A declared dependency inventory records the relationships someone has identified. A dynamic trace observes accesses in the execution it captures. None of these automatically proves complete future semantic coverage.

The exact fixture histories, route decisions, scanner findings and observed output identities remain in private research custody.

## 5. Discover dependencies rather than merely traverse them

A reported constructed dependency-discovery experiment uses two generic contexts, A and B, with eighteen mutations in each. Three deterministic fixture functions produce distinct derived outputs. A fresh evaluation supplies the reference output for each mutation. These names are generalized descriptions, not the original fixture implementation.

The fixture models dependence on selection, source inputs, an interface contract, toolchain context, transformation logic, membership and optional-input existence. The experiment compares policies by reusing prior outputs for tasks they do not select, then comparing the results with fresh output. The original harness is not distributed.

| Policy | Stale scenarios /36 | Task recomputations | Virtual reads |
|---|---:|---:|---:|
| Full recomputation | 0 | 108 | 402 |
| Literal static scanner | 8 | 34 | 156 |
| Declared map | 8 | 38 | 172 |
| Context A trace reused without context binding | 1 | 52 | 246 |
| Context trace, value reads only | 6 | 38 | 172 |
| Complete context-bound fixture trace | 0 | 54 | 256 |
| Union of both known contexts | 0 | 58 | 276 |

The experiment shows why a trace learned in one context may miss an input selected only in another. It also demonstrates that dependency observation cannot be limited to reading existing values.

Suppose an optional configuration file is absent during a training execution. A later change creates that file. If the program's fallback behavior depends on its existence, the absence itself was an input condition. Recording only successfully read values misses it. Similarly, listing a plugin directory creates a dependency on its membership, not just on the contents of the files already present.

The complete context-bound fixture trace captures value, existence and membership operations, including selectors. In this finite model it matches fresh output for every mutation. The two-context union also matches, but selects more work because it contains dependencies of both known contexts. Neither result establishes completeness in an arbitrary operating system, unseen context or concurrent environment.

The fixture's read wrapper refuses undeclared access during execution. When a new plugin expands the dependency set, an execution with the old allowlist can be blocked. That is a useful containment outcome, not successful qualification. The input inventory must be rediscovered or corrected under legitimate authority before proceeding.

Actual OS tracing, concurrency, nondeterminism and ambient inputs were not modeled. The 252 comparisons are same-author constructed cases. Output equality is the evaluation criterion, not complete assurance equivalence. Stored experiment results preserve the other measures and limits.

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

A change of execution context can invalidate producer inputs, derived outputs or measurement semantics without changing consumer source. Establish fresh applicable baseline evidence; do not waive candidate generation or transfer verdicts solely because source is unchanged.

When testing a context transition, check that the negative control actually selects the transition route rather than an ordinary route. A deliberately constructed acceptance model can challenge this distinction; matching expected actions does not establish native qualification.

For paired measurements, distinguish summed job intervals from their elapsed envelope; neither is an invoice or avoided-cost estimate.

A source or environment transition can preserve an artifact label while changing its consumed inputs or consumer behavior. The resulting hypothesis needs exact-subject evidence and an applicable oracle; a successful recovery elsewhere is not sufficient.

These potential context changes explain why full re-execution alone is not a universal remedy. Repeating the same inadequate oracle may affirm the same incorrect behavior. Re-executing against a different unverified context may answer a different question. Chapter 6 will develop environment equivalence in greater detail.

## 7. Freshness, trust and execution attempts

A receipt has several distinct temporal properties: the time of the observed event, the period during which its bytes remain available, the semantic validity of its proposition, current trust in its producer, and current authorization to rely on it.

An old fact need not be false. A still-available artifact need not remain applicable. A provider's retention expiry is not automatically semantic expiry, and deleting a record from an online service does not invalidate every offline copy. A signature that was valid when issued may be insufficient under a changed trust policy.

A returned attempt projection can include earlier results. A failed attempt followed by a successful attempt does not prove that every job executed anew. Invalid intervals must not be silently clamped or counted as zero. A complete account requires actual execution records and applicable payload evidence.

A run identifier alone cannot distinguish which jobs actually executed. An attempt-aware accounting and evidence consumer must establish which execution or composition is actually referenced.

Identical workflow definitions and matching job names need not establish identical verification subjects. A static command trace may identify a source dependency without establishing complete closure, executed-work equivalence or safe reuse. Inspect consumed inputs and the actual execution record before relying on prior evidence.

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

The [Ekstazi study](https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf) reports mean end-to-end testing-time reductions of 32% across 615 revisions of 32 Java projects, 54% in long suites, and slowdowns confined to short-running suites (§4.3). These reported test-selection results depend on workload and study exclusions; they are not a general CI cost reduction.

[Regression Test Selection at Scale](https://research.google/pubs/regression-test-selection-at-scale-4/) examines selected confirmed breaking commits. Its candidate generation across 1,428 confirmed breaking commits captures 86% of failing tests (§IV-B); on the chronologically held-out test set, selecting 2,000 tests catches 40% of breaking commits (§V, RQ1). The denominators differ. Do not multiply them or treat test count as cost. The result supports studying early presubmit screening, not substituting it for equal mandatory qualification.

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

**Exercise 4. Interpret context equivalence.** In a constructed scenario, a comparison of old and new baseline measurements succeeds. Explain why that does not establish that a candidate verdict generated under the old production context applies to the new context.

**Exercise 5. Interpret attempt and freshness.** A run at the same head failed in attempt one and passed in attempt two. An artifact remains available, but trust in its producer is unresolved. Identify which evidence must be established before reliance and explain why another run under the same untrusted producer may be insufficient.

**Exercise 6. Compare incremental costs.** In the illustrative model, f=10, t=4, d=2 and M=80. At what workload do costs tie? Which route costs less at 15 and 25 events? How does the answer change if d rises to six?

**Exercise 7. Challenge the discovery evidence.** A complete context-bound trace matches all 36 fresh fixture outputs, with 54 task recomputations rather than 108. State the legitimate conclusion and identify at least three reasons it does not establish native assurance equivalence or a 50% cost saving.

**Exercise 8. Handle delayed revocation.** Under the discrete successful-polling model, p=10 time units. Calculate the mean and maximum detection delay. What changes if polling fails without a stale-age limit?

[Worked solutions and feedback](../practice/03-invalidation-solutions.md)

## Engineering takeaway

A change invalidates evidence when it breaks a condition needed for the proposition to remain applicable. That determination depends on the actual subject, semantic dependency closure, context, oracle, attempt, producer and authority. Correct graph traversal is not a substitute for complete discovery. Full re-execution can repair some missing evidence, but cannot manufacture a correct oracle or legitimate authority.

In Chapter 4, we will examine how these validity and coordination constraints interact with increasing candidate arrival rates. Faster implementation can amplify downstream work and invalidate speculative evidence, but it can also be useful when the delivery system has the necessary capacity.

[Chapter 4: Agentic development saturation](04-agentic-development-saturation.md) · [Chapter 2](02-qualification-cadence.md) · [Contents](../README.md)

## Evidence and further study

Historical records and exact replay materials remain in private custody. Constructed examples and mathematical results are identified as such; scholarly and platform references remain subject to appraisal and attribution review.

The research does not establish independent oracle or reviewer acceptance, full historical native fault/fix execution, complete artifact payload verification, actual discovery and maintenance cost or matched equivalent-assurance lifecycle delivery. The instructional examples do not close those gaps. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 3](../practice/harbor-dispatch-case.md#3-invalidation-decide-which-receipts-survive) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#3-invalidation). [Laboratory 1](../practice/labs/assurance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
