# Chapter 6: Execution Environment Equivalence
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** distinguish reproducibility, correctness, provenance and acceptance; identify which verification obligations can transfer between environments; challenge a proposed equivalence with relevant counterexamples; recognize execution and trust boundaries; and compare local, hosted and mixed qualification routes without assuming equivalent assurance.

Chapter 5 established that reducing delivery-system complexity is useful only when the resulting mechanism preserves the required evidence and authority. Moving verification to another environment is a common proposed simplification. This chapter develops the retained Chapter 06 research to establish when that move is defensible.

## 1. Same source, different qualification result

The historical Case E Windows campaign provides a useful starting point. In Case E record, the harness recorded thirteen passing tests, followed by zero selected tests for a required stage. It refused qualification. In Case E record, the corrected harness succeeded against the same product source revision.

Both runs were on Windows runners. Their difference did not require a change to the product source. The qualification harness was part of the relevant execution context.

The later log explicitly excludes several acceptance conditions, including clean offline host behavior, active-native stop timing, memory and quality thresholds, historical comparison and independent acceptance. Those exclusions matter. The successful harness is evidence within its tested scope, not proof that every Windows consumer obligation is satisfied.

The earlier and later job durations were 1,129 and 1,434 seconds. The corrected harness may perform different required work; the durations are not a matched performance comparison. A faster failing or incomplete route is not economically equivalent to a route that establishes the required proposition.

This case reveals the inadequacy of a familiar question: "Does it pass locally?" To decide whether local execution is sufficient, we must first know what passed, what the intended decision requires and which conditions could change the result.

## 2. Different propositions, different evidence

Execution environment equivalence is not a global property of machines. A developer workstation, agent sandbox, container, virtual machine, self-hosted runner and hosted runner may each establish useful evidence for some obligations and fail to establish evidence for others.

| Proposition | What evidence can establish | What it does not establish by itself |
|---|---|---|
| Rebuildability | A build completes under the stated conditions | Reproduced output or correct behavior |
| Reproducibility | Specified outputs can be reproduced from stated inputs | Correctness, independent origin or current authority |
| Artifact identity | Equality of bytes under verified digest and custody assumptions | Same behavior under different inputs or environment |
| Observational equivalence | Same specified observations on a stated workload | Universal behavioral equivalence |
| Functional correctness | A requirement holds under an adequate oracle and scope | Trusted origin or permission to release |
| Provenance | Authenticated origin or process claims under a trust root | Completeness of every dependency or correct behavior |
| Execution trust | Reliability of execution and evidence under a stated threat model | Correct detector or relevant target |
| Acceptance | Required evidence is sufficient for a current authorized decision | Perpetual authorization or actual user benefit |

These propositions are complementary rather than interchangeable. A reproducible build can reproduce an incorrect artifact. A correctly signed artifact can still be functionally wrong. Different binaries can satisfy the same bounded behavioral requirement. A legitimate refusal on an unsupported platform can establish a negative capability obligation without demonstrating positive capability.

An engineer should therefore ask what proposition a particular observation establishes before deciding where the observation must be obtained.

### Containers are useful boundaries, not universal substitutes

A container can constrain many software dependencies and simplify repeatable execution. A virtual machine can expose a guest operating system different from the host. Neither label establishes all the relevant conditions.

A pure algorithm may need only a specified interpreter and closed inputs. An installed application may depend on package metadata, search paths and permissions. Native device behavior may depend on a driver, firmware, physical hardware and the applicable operating system. A real service may depend on credentials, network topology, external state and policy. A container that faithfully represents one proposition can be insufficient for another.

The same reasoning applies to hosted CI. Provider-controlled provenance and execution may establish a distinct trust or procedural obligation. A hosted runner is not automatically the customer's target, and an actual native platform does not automatically provide independent administration or an adequate oracle.

## 3. Establish a defensible transfer

Suppose a required obligation O concerns a proposition P about the exact subject S, relevant environment projection E and workload W. An earlier receipt r establishes a proposition Q under its own detector, oracle and execution assumptions. The decision is whether Q supports P for the intended target.

The environment projection includes the dimensions relevant to that obligation. It may include resolved dependencies, toolchain, source checkout bytes, resource limits, filesystem behavior, configuration, credentials or target hardware. It is not necessarily a complete machine inventory.

Let C be the set of target states consistent with validated evidence, current trust and authority, temporal validity and the explicitly justified mapping. A sufficient transfer criterion is:

$$
C\ne\varnothing
\quad\land\quad
\forall c\in C:\ Q(c)\Rightarrow P_O(c).
$$

Here Q(c) denotes the source proposition interpreted under the justified mapping and assumptions, rather than an assertion that the original execution happened in target state c. The original receipt must establish Q in its own context. The actual decision must also accept this type of evidence for O, and all complementary obligations must remain covered.

The nonempty-set condition matters. If the specified target is impossible or the assumptions contradict one another, a vacuous implication is not evidence of qualification.

~~~mermaid
flowchart TD
  O[Required proposition on exact target] --> C[Identify relevant subject and environment]
  R[Validated source receipt] --> P[Establish source proposition]
  C --> M[Justify directional implication]
  P --> M
  M --> T{Trust, freshness and authority valid?}
  T -->|Yes and all obligations covered| A[Eligible evidence for decision]
  T -->|No or unknown| H[Complementary evidence or hold]
~~~

*Conceptual decision diagram adapted from the original transfer model. It is not an automated proof of a complete environment inventory.*

A single compatible counterexample where Q holds but P fails defeats the proposed implication. Obtain more relevant observations, narrow the transfer or require target execution.

Equivalence can also be directional. Passing a stronger detector may imply a narrower proposition, while the narrow detector cannot establish the stronger result. Combining transfers through several environments requires compatible intermediate propositions, preserved assumptions and current trust. Similarity is not automatically transitive.

For a constructed example, suppose two numeric observations are considered close when their absolute difference is at most one. Values 0 and 0.75 are close; 0.75 and 1.5 are close; 0 and 1.5 are not. A chain of pairwise tolerance matches does not establish the endpoint match. Exact equality of fixed observations has different properties.

The practical criterion is therefore not "these machines are equivalent." It is "this evidence establishes this required proposition for this target under these verified conditions."

## 4. Challenge environmental assumptions with actual execution

The first environment-controls experiment ran twenty actual subprocess cases and twelve synthetic receipt predicates in a Linux x86-64 sandbox. All thirty-two classifications matched their stated expectations. The same archive was exercised under different conditions.

| Changed condition | Observed outcome in the fixture |
|---|---|
| Source, clean root and archive routes | Expected result |
| Hash seed or working directory | Expected result preserved |
| Missing payload or case mismatch | Exit one |
| Incorrect payload | Exit zero, semantic failure |
| Configuration MODE or timezone | Same archive, changed behavior, exit zero |

The fixture demonstrates both relevant differences and portability nulls. Not every environmental change invalidates the proposition. The selected hash-seed and working-directory changes preserved the expected behavior. But byte identity did not protect the behavior against the configuration and timezone changes.

The archive execution was not an installed-package test. The parent environment was inherited, the same author supplied the oracle, and only two repetitions were performed. The result does not establish hermetic execution or general cross-platform behavior.

### A clean checkout is not necessarily the same consumed input

The later Git checkout-boundary experiment used actual disposable repositories. A candidate passed its test, but the changed-base integration subject failed. The candidate result could not automatically qualify the merged subject.

A separate control intended to construct two clean worktrees at the same tree identity, one using LF and the other CRLF checkout bytes. In the original Linux x86-64 run (Git 2.47.3), the bytes differed, both passed a normalized-text oracle, and all five expected classifications matched. Independent review reproduced only four of five on Windows 11 (Git 2.55): both clones contained CRLF bytes. The experiment set `core.autocrlf=false` for one clone but left `core.eol` unspecified. This was a flaw in our fixture, not a refutation of the checkout-boundary mechanism.

The exact original script reproduced the failure on Linux when `core.eol=crlf` was injected. The corrected fixture explicitly binds `eol=lf` and `eol=crlf` through repository-local attributes before checkout, preserving the same tracked tree. It verifies the actual bytes of both fixture and consumer input, clean status, effective attributes, common candidate and normalized behavior. Across four combinations of injected `core.eol` and `core.autocrlf` it matched all 20 classifications on Linux. These are controlled repetitions, not a cross-platform success rate. Native Windows and macOS successor validation remains open.

| Observation | LF clone | CRLF clone |
|---|---|---|
| Original adverse replay: fixture bytes | `73 61 6d 65 0d 0a` | `73 61 6d 65 0d 0a` |
| Corrected replay: fixture bytes | `73 61 6d 65 0a` | `73 61 6d 65 0d 0a` |
| Corrected replay: normalized text | `same` plus newline | `same` plus newline |

The failure is itself an example of the chapter's method: verify the fixture's environmental assumptions before transferring the result. A passing normalized oracle does not demonstrate that an intended byte-sensitive adverse control was actually created. The correction record and its local reproduction instructions are kept with the withheld research materials and are not part of this edition.

These results are compatible rather than contradictory. If the required proposition is byte-sensitive, tree identity and clean status are insufficient. If a justified normalized-text contract is the relevant requirement, both observations may support it. The raw Git results preserve the commit, tree and file identities.

Chapter 3 introduced semantic dependencies and input projections. The checkout experiment shows why those projections must include actual consumed inputs rather than assume that a Git identifier describes every observable byte.

## 5. Install the actual distribution and test the actual behavior

A source checkout can contain data files and dependencies absent from a package. A package can install successfully yet produce the wrong result. Archive integrity, installation success and consumer correctness must be tested as different propositions.

The wheel and boundary replay used selected exact historical Case G archive and RECORD-validation functions, not the entire historical qualification gate. It constructed six wheels, installed each offline in a fresh target with pip, checked installed payload identity and executed a literal behavioral oracle.

| Fixture group | Archive and installed payload checks | Consumer result |
|---|---|---|
| Four correct wheels | Accepted | Correct behavior |
| Wrong-result wheel | Accepted | Incorrect result, exit zero |
| Missing-payload wheel | Accepted | Consumer failure, exit one |

The two adverse packages were internally consistent according to the tested structural predicate. Their installed bytes agreed with the expected package entries, excluding the installer-rewritten RECORD. Those observations did not establish that the intended consumer requirement held.

The same extracted predicate refused malformed RECORD data, case collisions, Unicode and ZIP symlink entries in the selected controls. These favorable results matter: a structural verifier supplies a useful bounded capability. It does not become defective merely because a separate behavioral oracle is required.

The behavioral oracle was separately expressed from the archive predicate but authored by the same investigator. These are constructed packages, not defects established in the released studied control distribution.

A practical verification sequence for an installed artifact is to establish its intended identity and inventory, install in an appropriate clean environment, verify actual dependency or import resolution, execute the intended consumer operation and observe the required behavior. Do not substitute an editable source checkout for an installed-package requirement. Where an artifact must be independently acquired or verified, a local build and install from the same principal do not discharge that additional obligation.

### Enforcement is not correct reporting

The original wheel/boundary experiment contained one unexpected prediction. A process subject to a file-size limit was asked to write 2,048 bytes. Only 1,024 bytes were written; an error occurred during implicit finalization, but the process returned zero.

The resource-status follow-up tested the mechanism twice:

| Case | Exit | Bytes written |
|---|---:|---:|
| Implicit finalization with limit | 0 | 1,024 |
| Explicit close with limit | 1 | 1,024 |
| Uncapped positive control | 0 | 2,048 |

The operating system enforced the limit. The first process nevertheless misrepresented the required completion. This separates OS enforcement, actual effect and status propagation, just as Chapter 1 distinguished a detector from its reporting path.

The original failed prediction remains in the record rather than being replaced by the follow-up. Twenty of twenty-one original wheel/boundary expectations matched; all six follow-up classifications matched. A failed prediction that leads to a better explanation is a substantive finding, not a number to hide.

Other actual local controls demonstrated permission denial under a different UID, ordinary and no-follow link access, and refusal of an incompatible ELF header by the loader. The altered ELF header is a synthetic input, not an execution on ARM hardware. A second UID is not an independently administered execution principal.

## 6. Reproducibility, compiler diversity and cache validity

The compiler and cache drift experiment illustrates the difference between identical inputs, identical outputs and equivalent observations.

GCC and Clang generated distinct binaries that produced the same scoped fixture result. This is not evidence of general behavioral equivalence or independent verification of the compilers. It demonstrates that byte identity is not a necessary condition for a particular observed semantic property.

The experiment also showed that a source-only cache key remained unchanged after a header or compiler flag changed the required result. Reusing the cached output then returned stale behavior. An expanded fixture key recovered the expected result; an unrelated-file change and restoration of earlier inputs served as favorable controls. The expanded key still omits arbitrary transitive toolchain and ambient dependencies. It is not a general build-cache specification.

A cache hit supplies evidence that the cache mechanism matched its key, not that the key includes every required input. Chapter 3's dependency discovery problem applies directly. A cache intended to accelerate a build may permit restoration from a related prefix. That can be legitimate under its contract without qualifying the restored output for admission.

### What rebuild studies establish

The [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/) gives a precise goal for reproducing specified artifacts from stated inputs and conditions. The original research also appraises complementary hermetic-build, provenance and cache contracts.

Published empirical findings illustrate why both favorable and unfavorable results must be retained.

| Study | Reported observation | Important boundary |
|---|---|---|
| [Malka, Zacchiroli and Zimmermann, 2025](https://arxiv.org/html/2501.15919v1) | 709,816 package instances; 99.68–99.95% rebuildability and approximately 69–91% byte reproducibility across historical Nix revisions | Historical cached dependencies/assets; not a cold transitive build or independent native acceptance |
| [Solarin, 2026](https://arxiv.org/html/2602.17678v1) | About 56% of 2,000 sampled repositories' Dockerfiles buildable; 2.7% of buildable images bitwise reproducible by default | Selected repository and image population, different inputs and treatment |
| [PhantomRun, 2026](https://arxiv.org/html/2604.27075v1) | 4,248 of 4,628 failing embedded builds reconstructed; 49/50 sampled reconstructed outcomes and 47/50 normalized diagnostics match | Failure-only population; reconstruction is not necessarily matching outcome; not native runtime evidence |
| [Java buildability study, 2026](https://doi.org/10.1007/s10664-026-10806-6) | 43.2% on JDK17 versus 67.4% on at least one tested JDK | Tests excluded; not a local-versus-hosted qualification trial |

The PhantomRun nonreconstructed cases included missing hardware, removed or outdated repositories, proprietary toolchains and implicit dependencies. These limitations are part of the result. The reported positive reconstruction rate does not establish full coverage of a project's possible failures.

Do not compare the Nix and Docker rates as competing estimates of one universal reproducibility probability. The units, populations, caches and interventions differ. None establishes that a particular consumer can dispense with native verification.

Wheeler's [diverse double-compilation work](https://dwheeler.com/trusting-trust/dissertation/html/wheeler-trusting-trust-ddc.html) addresses compiler/source correspondence under explicit assumptions. It does not require unrelated compilers to produce the same binary for every program or establish freedom from all faults. The bibliography and appraisal identify where source methods and proofs have not been fully reconstructed.

## 7. Trusted evidence and legitimate authority

Even a correct observation needs an acceptable evidence producer and a valid decision context. A signature can establish integrity and key possession under its verification assumptions. It cannot independently prove that the signed claim is true.

The local wheel/boundary controls performed actual Ed25519 verification. A correct-key signature verified; a tampered message and wrong key were refused. Both generated keys were controlled by the same experimental principal, and the original keys were discarded. This is a useful cryptographic control, not evidence of independent administrative trust.

The compiler/cache controls also show why recomputing a checksum and presenting it with changed content is insufficient when an independently retained expected pin is required. A self-relabelled checksum failed the retained-pin comparison. The expected identity must come from an appropriately trusted source.

[SLSA v1.2 build requirements](https://slsa.dev/spec/v1.2/build-requirements) and [artifact verification guidance](https://slsa.dev/spec/v1.2/verifying-artifacts) distinguish authenticated provenance, isolation, expected parameters and trusted builder identity. Higher build levels require particular platform properties; the trusted platform itself remains a trust assumption. Dependency completeness is best effort even at L3. The [GitHub attestation contract](https://docs.github.com/en/actions/concepts/security/artifact-attestations) is a related provider mechanism, not proof of automatic compliance with a different specification edition. The research-date appraisals do not establish current repository configuration.

A provenance statement about building an artifact does not automatically establish that a required test executed. A test statement does not establish current release permission. Each required proposition needs applicable evidence and authority.

### Time and the authority boundary

Suppose authority is checked before a protected operation. Between the check and the actual effect, authorization may be revoked. A valid earlier observation does not by itself establish permission at the later transition.

The SQLite revocation-race experiment used two local database connections. A stale read permitted unsafe admission in the constructed schedule. A serialized transaction committed before the competing revocation, while unknown or revoked authority caused hold. All twelve classifications matched, including expected unsafe controls.

The local transaction establishes an ordering only within its protected boundary. A separate external destination may not share that boundary. The stale-mirror variant uses the same stale-read mechanism rather than an actual deployed replica. The raw event label for the insert is not the actual durable commit; the subsequent transaction-commit event is authoritative.

This is the same distinction developed in Chapter 5: an atomic local check is not proof of current global authority. A proposed evidence transfer must preserve current permission at the decision or effect boundary, not only at the moment its receipt was issued.

## 8. Where should each obligation execute?

Rather than choose a global local-first or hosted-first policy, enumerate the mandatory propositions for one transition and identify eligible locations for each. The following is a condensed teaching version of the research transfer matrix.

| Obligation | Potentially portable evidence | Complementary or actual-target evidence |
|---|---|---|
| Closed-input deterministic source predicate | Any adequately controlled and trusted execution | Additional target tests if the property is not closed-input |
| Integrated subject and checkout bytes | Verified actual subject and relevant projection | Requalification if base or checkout semantics change |
| Artifact identity and inventory | Verified byte/inventory evidence | Deployed readback or independent consumer when required |
| Kernel, ABI, device or principal behavior | Only under justified relevant equivalence | Actual relevant native target when equivalence is not established |
| Installed CLI/import behavior | Clean representative installation | Actual required consumer environment and installation path |
| Service identity, live binding and network behavior | Mock or dry-run is diagnostic | Real required service under authorized conditions |
| Protected check or release admission | Advisory evidence where accepted | Actual current decision/effect authority |

Portable means a candidate for transfer after subject, projection, detector, trust and authority are established. It is not approval. Stale, revoked or wrong-subject evidence cannot be made applicable by changing its execution location.

### Historical cases that expose missing complementary evidence

The historical ledger records several distinct examples. They are deliberately selected mechanism cases rather than a sampled comparison population.

- Case E Linux installed stage recorded source, binary and manifest identities but failed the required typed batch-limit refusal. A different adaptive-success run addressed different source and obligations. Do not infer a causal platform effect.
- Case E reconstructed Windows comparison passed scoped throughput/output checks on rebuilt historical sources; original VM binaries were unavailable. A distinct-version rollback run passed the documented development-package transition, not production acceptance.
- Case B [case record] records successful v0.4.6 publication and outstanding independent consumer attestation and tamper acceptance. Publication is not consumer validation.
- Calculator [case record] specifies clean-root and graph/byte comparisons; the criteria are not passing receipts.
- Case C [case record] reports a Codespace storage-startup failure despite passing runner CI. Exact paired resource and subject identities remain incomplete.
- Case A [case record] contains a verified lockfile-only source revision and reported unchanged 2,218/2,218 proof projection, but also failed full-gate areas. The narrower evidence is not full acceptance.
- Case I [case record] reports a release-backed add-on availability gap despite stubbed tests and green CI families. The historical audit is not freshly verified customer availability.

The original records distinguish direct provider observations, exact source inspection, reports and proposed criteria. None of the examples licenses generalizing from one environment to every other environment. The useful question is which additional observation would discriminate the relevant failure from a valid outcome.

## 9. Compare placement economics without assuming portability

Chapter 5 established that an optimization must be compared against the actual incumbent. Moving work is no exception.

Consider assignment of mandatory obligations to eligible execution environments. A feasible assignment covers every obligation with sufficient applicable evidence under current authority. Costs may include setup, execution, queue and contended resources, transfer and verification, maintenance, drift, diagnosis, review, migration and recovery. Keep occupied time, elapsed path, actual billing and labor separate until their comparison units are justified.

If the incumbent recurring cost per equivalent item is b, the alternative cost a, and the fixed transition cost M, a simple stationary model requires:

$$
N(b-a)>M
$$

for positive net benefit over N comparable items. If b≤a and M≥0, increased volume cannot produce a strict benefit under these assumptions. Real resource contention, failure distributions and changed obligations may alter this comparison.

### The actual historical baseline

The research recovered Case G PR [case record]'s CI run and Docker run. Their provider head differs from the actual merged checkout. The observed thirteen CI job intervals sum to 9,071 seconds; Docker adds 28 seconds. For CI attempt 1, the job envelope is 2,634 seconds (00:46:49–01:30:43 UTC on November 19, 2026); the provider run-record span from creation to last recorded update is 2,653 seconds (00:46:31–01:30:44 UTC). The 19-second difference is not a measurement of scheduler queue time or billed overhead. These are distinct timestamp boundaries.

Two named jobs, checks and plugin, occupy 87 seconds in this historical roster. If their full obligations could be established elsewhere and that transfer were authorized, at most those 87 seconds of the recorded roster would be removed by relocating those jobs alone, approximately 0.956% of total occupied time. This is a conditional gross occupancy bound, not a global portability bound, billing estimate or net saving.

| Proposed placement | Current evidence disposition |
|---|---|
| Unchanged historical roster | Observed baseline, not today's qualification |
| Local-first with required hosted/native complement | Transfer and authority unresolved; relocation bound conditional |
| Hosted-first with local target complement | No observed matched counterfactual |
| Minimal mixed obligation placement | Actual obligation decomposition and authority unresolved |
| Local-only replacement | Ineligible to rank absent evidence covering all required native, integrated and authority obligations |

The roster evidence records Windows, Docker and separate principal legs. The earlier effective required-check authority is incomplete; a branch-protection read returned HTTP 403. A rule inventory is not a complete historical permission proof.

### A favorable forecast is not an experiment

The initial and expanded placement models produce 2,354 constructed assignments. The expanded model contains 576 profiles and four assignments per profile, with trust and target availability stipulated independently. It has 324 all-hold profiles, 144 eligible synthetic hosted-hosted baselines, 432 feasible assignments and 40 multiple nondominated sets including ties. Local-only, hosted-only and mixed placement can each appear on a modeled cost/latency frontier.

These are not probabilities of success. The model's queues are serial penalties, setup is excluded from per-item elapsed and contention is not calibrated. The stored outcomes and arithmetic audit preserve their separate denominators.

An actual local rebuild/reuse fixture performed the same clean pip installation, archive, byte and behavioral checks against identical artifact bytes. The two paired rebuild times were 1.991498 and 1.691907 seconds; reuse took 1.805575 and 1.721561 seconds. The paired differences have opposite signs, and the difference between medians is about 0.078 seconds. This is no robust saving, and independent artifact acquisition, labor, billing and actual incumbent equivalence remain unmeasured.

The research thus supports studying mixed placement, not selecting a universal locality policy.

## 10. Apply the method: qualify a proposed environment substitution

Choose a single required proposition and the actual decision that consumes it. For example, investigate whether a deterministic source predicate currently executed on a hosted runner can be established in a controlled local environment. Do not assume that the entire job is portable because one command is.

1. **Identify the current subject and obligation.** Recover the actual integrated checkout, required detector and expected outcome, not simply the candidate head or job name.
2. **Enumerate relevant differences.** Include toolchain, resolved inputs, checkout bytes, target OS and resource conditions, artifact installation, service identity and trust where relevant.
3. **Establish the mapping.** State why the source observation implies the target requirement. Retain every unverified assumption; do not infer equivalence from matching labels.
4. **Challenge the mapping.** Use valid controls and adverse cases that change relevant dimensions, including wrong payload, hidden dependency, changed integration base, missing execution or wrong producer. Include irrelevant changes to test unnecessary refusal.
5. **Preserve complementary qualification.** Verify actual installed, native, service, independent or provider-bound evidence that the alternative does not supply. Establish legitimate authority before substituting a required mechanism.
6. **Measure the whole intervention.** Record actual resource and elapsed time, setup, transfer, verification, invalidation and maintenance costs. Compare matched eligible alternatives and include no change.

The appropriate result can be legitimate reuse for a narrow proposition, a hybrid route, an unchanged hosted or native mechanism, fresh qualification or a hold. A mandatory producer-trust or authority condition cannot be supplied by a faster unrelated test.

Use existing records and disposable local fixtures for the initial investigation. Do not allocate hosted CI, change required checks, access production credentials or deploy a replacement as part of this exercise without separate legitimate authority.

## 11. Test your reasoning

**Exercise 1. Separate the propositions.** An artifact is byte-identical and correctly signed, but fails under a target timezone. Which propositions are supported and which fail? What additional evidence is needed?

**Exercise 2. Challenge equivalence.** A numeric tolerance is one unit. Values 0, 0.75 and 1.5 form two adjacent acceptable comparisons. Does that establish endpoint equivalence? How does this relate to environment-transfer composition?

**Exercise 3. Evaluate a clean checkout.** Two clean worktrees share a tree ID but have different newline bytes. A normalized-text test passes in both. When can its verdict transfer, and when should a byte-sensitive check remain?

**Exercise 4. Diagnose installed behavior.** A wheel installs cleanly and its entries match the archive manifest, but the CLI returns an incorrect value with exit zero. Identify the missing proposition and propose one adverse and one positive control.

**Exercise 5. Interpret resource enforcement.** A size limit allows only 1,024 of 2,048 requested bytes, but a process returns zero. Did enforcement fail? What should a qualification mechanism observe?

**Exercise 6. Assess trust and revocation.** A signature verifies under a generated key. The same investigator controls producer and verifier; authority is revoked after a preflight read. Explain why the signature and preflight do not establish independent or current authorization.

**Exercise 7. Compare historical placement.** Two jobs occupy 87 seconds of a historical 9,099-second roster. Calculate their proportion. What must be established before calling it a saving, and why does it not measure maximum portability of the entire pipeline?

**Exercise 8. Choose complementary evidence.** A proposed local route passes deterministic source tests but uses mocks for service authentication and never installs the package. Which obligations may be portable, and what remains necessary before release?

**Exercise 9. Interpret a favorable rebuild study.** Explain why a high rebuildability rate using historical cached dependencies does not establish bitwise reproducibility, independent provenance or operational success. Identify a fair claim from the actual study.

**Exercise 10. Find the missing environmental input.** Using the outcomes reported in Section 4 (the fixture itself is not part of this edition), predict which classification fails when `core.eol=crlf` is injected into the historical fixture. State what you would inspect in both hashes, clean status and tree identity, and what the successor must show under the four documented configuration combinations. Explain why the corrected experiment does not establish native Windows or macOS qualification, and identify one additional real consumer for which exact bytes matter.

[Worked solutions and feedback](../practice/06-equivalence-solutions.md)

## Engineering takeaway

Evidence belongs to a proposition, not a machine label. Local and hosted execution can both supply valuable qualification when their actual subjects, inputs, oracles, trust and authority are appropriate. Preserve distinct native, installed, service and governance requirements; challenge proposed transfer mappings rather than assume them. Only then compare the economics of alternative placement.

Chapter 7 turns from evidence for an engineering transition to the actual product and operational consequences that transition is supposed to produce.

[Chapter 7: Product quality and operational consequences](07-product-quality.md) · Full research · [Chapter 5](05-pipeline-complexity.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 06 v0.4 · Claim register · Historical ledger · Bibliography · Adversarial review · Closure crosswalk · Native validation handoff.

The original execution campaigns contain 96 evaluations, with 95 matching stated expectations and one retained adverse prediction. They combine actual sandbox execution and constructed predicates, not independent population observations or an empirical success probability. The 2,354 placement assignments are separate constructed sensitivity evaluations. Full native target coverage, independent administrative trust, actual matched alternative qualification, billing, labor and delivered outcomes remain open. The original campaign counts are historical. The F-02 exact-source replay and successor add separate local observations; they do not replace the original data or establish native equivalence. Actual reader comprehension and rendering validation remain open.

## Continue the practical thread

Apply [Harbor Dispatch decision 6](../practice/harbor-dispatch-case.md#6-equivalence-test-the-actual-distribution) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#6-equivalence). [Laboratory 3](../practice/labs/environment.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
