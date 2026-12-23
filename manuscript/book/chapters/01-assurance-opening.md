# Chapter 1: The Economics of Assurance
*Published edition, 16 December 2026. All rights reserved; see RIGHTS.md.*

**What you will learn:** distinguish an obligation, detector, oracle and decision; evaluate the marginal contribution of a verification mechanism on a stated benchmark; identify when evidence is insufficient to retire a check; and explain the difference between resource consumption and elapsed time.

This reader-facing chapter develops the retained Chapter 01 research, including its mathematical model, literature, historical evidence, common-mode experiments and cost boundaries. It also draws on Chapter 10's later exact-source writer replay. Full derivations, protocols and raw historical records are held in restricted custody and are not linked from this edition; only the constructed detector-overlap and fuzzing experiments are retained and linked here. Technical and reader review are still open.

## Start with what must be true

Suppose a repository contains a tool that verifies an artifact before it may be released. The tool can compile successfully. It can execute every configured test. Its workflow can turn green. Yet an invalid artifact must still be refused, and the refusal must be represented truthfully to whichever mechanism decides whether a release is permitted.

The requirement that an invalid artifact be refused is an *obligation*. A verifier or test capable of discovering the violation is a *detector*. The expected result against which it judges an observation is an *oracle*. The subsequent decision about whether a release may proceed is an *admission decision*. The four terms are related but not synonyms.

An obligation describes what matters. A detector describes a means of gaining evidence about it. The oracle supplies a standard of expected behavior. Admission uses applicable evidence and legitimate authority to permit or refuse a transition.

The distinction is practical. Two checks might both test invalid-artifact rejection. One might also test that an incorrect semantic result is never transported as a successful process exit. Even if the second check seems to exercise the same code, it could expose a different failure in the delivery evidence chain. Removing it because the first check passes would be a different proposition from demonstrating its redundancy.

Here is a conceptual model of that chain:

```mermaid
flowchart TD
    A[Applicable obligation and authority] --> B[Challenge with justified expected outcome]
    B --> C[Execution against identified subject and environment]
    C --> D[Semantic observation and verdict]
    D --> E[Truthful status and bound evidence]
    E --> F[Applicable admission decision]
```

A status gate can detect a missing required check even if it cannot itself verify the semantics of the product. A semantic test can detect a defective artifact even if an adapter wrongly reports success. The two mechanisms can complement one another. Adding more gates cannot recover information that no applicable detector ever observed.

## A small experiment in marginal assurance

The simplest way to investigate overlap is to create a defined challenge population and record what each detector actually detects. Let the following four *invented* fault cases be equally weighted. A one means the detector ran against the stated case and detected it; a zero means the detector ran and missed it. This is an instructional example, not data from an actual repository.

| Constructed fault case | A: semantic verifier | B: second semantic check | C: status-path check |
|---|---:|---:|---:|
| Invalid input accepted | 1 | 1 | 0 |
| Invalid result interpreted as valid | 1 | 0 | 0 |
| Independent semantic boundary missed | 0 | 1 | 0 |
| Failure translated into success | 0 | 0 | 1 |

Detector A detects two of the four cases. Detector B detects two. Counting these as four detections would double-count the first case. Together they detect three distinct cases. Adding C expands the benchmark coverage to four.

For a finite, fully observed set of cases with declared nonnegative weights and positive total weight, the Chapter 01 model defines benchmark assurance as the weighted fraction of cases detected by at least one detector in the chosen set. In this equally weighted example, the calculation reduces to:

```text
A({A})      = 2 / 4 = 0.50
A({A, B})   = 3 / 4 = 0.75
A({A, B,C}) = 4 / 4 = 1.00

Marginal contribution of B to A = 0.75 - 0.50 = 0.25
Marginal contribution of C to A+B = 1.00 - 0.75 = 0.25
```

The conclusion is narrow: C contributes a distinct detected case to this portfolio on this challenge population. The 100% value for the complete portfolio does not establish the probability that a product is correct. It says nothing about faults absent from the four constructed cases, false blocks, environment variation, actual authority or the cost of the checks.

In a fixed set model with deterministic noninteracting outcomes, adding a detector cannot lose a previously detected case. Actual CI workflows are not necessarily that simple. Adding a job may change dependency ordering, shared resources, cancellation, routing or verdict aggregation. Two separately named verifiers may share the same defective oracle. The mathematical result describes a useful baseline, not a universal operational law. See Chapter 01, sections 1.3 and 1.5 and the original six-case detector matrix.

## When a green workflow is wrong

The Case A example from the introduction supplies a real historical failure mechanism. In Case A record, generated-output writes were refused. The earlier workflow reported success despite the refused effect. Case A record changed the treatment of terminal rejection.

The subsequent exact historical source-pair replay, E10.8 used actual local Git repositories with rejecting hooks. The writer workload, clock, dispatch and external authority were stubbed. Six scenarios were evaluated against both historical implementations, twice. The original scripts returned exit zero for tested refusal scenarios; the corrected scripts returned exit four after one refusal. The no-change, authorized local landing and earlier-base-movement controls preserved their expected behavior. A race during push was not replayed. The experiment establishes this particular local failure and correction, not the complete behavior of hosted GitHub Actions or the incremental causal value of advisory control.

This is an example of why semantic outcomes, process status and actual effects must be tested separately. A legitimate no-change result, a superseded attempt and a failed operation that did not land can all have no new output. The correct disposition depends on why the output did not change. A rule that simply classifies every absent output as success or every absent output as failure would erase this distinction.

The useful lesson is not to return a specific numeric exit code in every tool. It is to define the outcome contract, preserve legitimate alternatives, distinguish retryable conflicts from terminal refusal and verify the actual effect when that effect is material to the decision.

## Measuring what another detector contributes

The small matrix introduces a more general calculation. Let `F` be the fixed set of relevant fault cases, `S` the portfolio of detectors, `w_f` a nonnegative weight assigned to case `f`, and `D(f,j)` the recorded outcome for detector `j`. For a fully observed, applicable population with positive total weight, the measured detection fraction is:

$$
A_F(S)=\frac{\sum_{f\in F}w_f\ \mathbf{1}\lbrace\exists j\in S:D(f,j)=1\rbrace}{\sum_{f\in F}w_f}.
$$

The indicator equals one if at least one detector exposes the case. The weights describe the chosen population or an explicitly justified weighting model; they do not manufacture knowledge of future fault prevalence. Define the incremental contribution and removal contribution respectively:

$$
\Delta A_j(S)=A_F(S\cup\lbrace j\rbrace)-A_F(S),\qquad
R_j(S)=A_F(S)-A_F(S\setminus\lbrace j\rbrace).
$$

The corresponding baselines matter. A detector that adds little to a large portfolio may be valuable in a smaller portfolio. The fixed-set model also gives a useful mathematical result: adding a detector cannot reduce measured union coverage, and its marginal coverage cannot grow as the baseline grows. This follows because the new detector contributes only cases not already covered. It is not a theorem about an arbitrary live workflow. Shared resources, cancellation, dependencies, changes to a gate's behavior and the order in which checks execute can alter the observations themselves.

For incomplete observations, define `W_D`, `W_M`, and `W_U` as the total weights of known detected, known missed and indeterminate cases in the same fixed population. Then:

$$
\frac{W_D}{W_D+W_M+W_U}\le A_F(S)\le
\frac{W_D+W_U}{W_D+W_M+W_U}.
$$

If seven of ten equally weighted cases are known detected, one is known missed and two are unresolved, the measured detection fraction lies between 70% and 90%. Neither 7/8 nor an exact 7/10 is a defensible complete-population result. These are identification bounds, not confidence intervals. A known applicable but untested obligation cannot be dropped simply to improve the denominator.

This framework also leaves several important outcomes outside its scalar fraction. A detector may erroneously reject valid work, diagnose a failure earlier, supply more specific information or meet an independent mandatory requirement. Keep those dimensions visible rather than trade them away for a higher detection percentage.

### A constructed test of overlap, duplication and absent results

The formula assumes that each recorded outcome means what the detector's name suggests. A new constructed experiment, separate from the historical cases and from the four-case matrix, tests that assumption on one obligation: Euclidean division on a finite domain. For every `n` from 0 to 29 and `d` from 1 to 5, a producer must return `(q, r)` with `n = d·q + r` and `0 ≤ r < d`. Those conditions determine the pair uniquely, so a brute-force search over the specification supplies the truth without calling the producer's arithmetic.

Six producer variants run on all 150 inputs. One is correct. Four carry planted semantic faults: a quotient one too small when the remainder is zero, which keeps the equality but breaks the upper bound; a quotient one too large when the remainder is positive, which keeps the equality but breaks the lower bound; a quotient off by one on every input, which breaks the equality; and swapped quotient and remainder. The sixth returns no result for the three largest values of `n`. Inputs on which a faulty variant still returns the correct pair count as legitimate output, giving 450 faulty and 450 legitimate combinations. The detectors are an equality check, a second, separately written equality check, a bounds check, a comparison with the reference, and a reference with a planted rounding error. A portfolio admits a combination only when every configured detector reports a pass. A detector given no result reports an error, and a missing detector outcome holds the combination.

| Portfolio | Faulty combinations admitted (of 450) | Legitimate combinations refused (of 450) |
|---|---:|---:|
| Reference, equality and bounds | 0 | 0 |
| Two equality checks | 179 | 0 |
| Equality and bounds | 0 | 0 |
| Reference alone | 0 | 0 |
| Faulty reference and equality | 81 | 244 |
| Equality and bounds, bounds outcome missing | 0 (all 900 held) | 450 |

![Constructed detector portfolios: faulty combinations admitted and legitimate combinations refused](../../figures/01-detector-overlap.svg)

The second row is a common-mode false success. Two detectors with different names and different code passed 179 faulty results: 69 with the upper-bound fault, 81 with the lower-bound fault and 29 swapped results for `d=1`, where swapping preserves the equality. Counting detectors suggests two observations. Both observed the same proposition, so they failed together.

The third row is a legitimate simplification. Removing the reference comparison from the full portfolio changed no decision on any of the 900 combinations. That is expected rather than fortunate: the equality and bounds checks together state the specification, and the specification has a unique solution. Here the simplification has two justifications, a proof that covers every input and an exhaustive check of this finite domain. Neither transfers to a detector whose obligation is not fully characterized.

The removal contributions show why the baseline matters. In the full portfolio, the removal contribution of each single detector is zero, because at least two detectors hold every faulty combination. Removing the reference and the bounds check together admits 179 faulty combinations; removing the reference and the equality check together admits 190. A zero removal contribution for each detector separately is not evidence that two can be removed.

The fifth row is an oracle error. A reference that rounds the quotient up shares the lower-bound fault's assumption. It passes all 81 of those faulty combinations and refuses 244 correct results that have a positive remainder. A reference is independent of a producer only to the extent that it does not share the producer's assumptions.

The last row and the sixth producer concern absent results. When the bounds outcome was missing, the gate held all 900 combinations rather than deciding on the equality check alone, which would have admitted the same 179 faulty combinations as the duplicate pair. The 15 combinations without producer output were held in every portfolio by an error, not by a semantic finding. A report that counted them as detected faults would overstate what the detectors established.

One author wrote the fixture, producers, detectors, truth and predictions, and the predictions were registered before the run. Agreement between prediction and observation therefore shows that the implementation does what was registered. The independent elements are the brute-force truth, the uniqueness argument and four planted gate and detector defects that the tests require to fail. Cost was recorded only as a count of detector evaluations, a stipulated unit; no timing was measured. The experiment establishes no fault frequency and no production detection rate. The [experiment](../../../proofs/detector_overlap.py), its [tests](../../../proofs/test_detector_overlap.py), the [per-combination dispositions](../../../proofs/results/detector-overlap.json) and an [inactive workflow template](../../../workflows/28-detector-overlap.yml) are retained with the reference collection.

## What coverage, mutations and historical faults can tell us

[Barr et al. (2015)](https://doi.org/10.1109/TSE.2014.2372785) survey the test-oracle problem: deciding whether an observed behavior meets the expected requirement. Automating test execution is distinct from automating that judgment. Specifications, inferred models and other oracle techniques can help, but their suitability depends on the information and assumptions they embody. This is background for the constructed common-mode examples, not an independent validation of their detection rates.

Structural coverage answers whether code or branches were exercised, not whether the oracle would recognize an erroneous result. Mutation testing deliberately changes a program to challenge its tests. Historical fault replay asks whether recovered behavior is detected at a specific source and environment. Each method supplies different information.

The literature reviewed in the underlying chapter illustrates why these distinctions are necessary. [Inozemtseva and Holmes (2014)](https://doi.org/10.1145/2568225.2568271) examine the relationship between coverage and test-suite effectiveness. [Just et al. (2014)](https://doi.org/10.1145/2635868.2635929) investigate the relationship between mutants and real faults. [Chen et al. (2020)](https://doi.org/10.1145/3324884.3416667) revisit the relationship among fault detection, adequacy and test-set size using 231 Defects4J faults, with a different selection and probabilistic coupling method. Their methodological disagreement matters: we cannot convert results from one selected benchmark into a general probability of correctness, or average incompatible estimates simply because they share a metric name.

[Petrović et al. (2021), Does Mutation Testing Improve Testing Practices?](https://research.google/pubs/long-term-effects-of-mutation-testing/) provide evidence about mutation testing across evolving suites. That work motivates studying how a detector changes over time, not a requirement to run exhaustive mutation testing on every commit. Equivalent mutants, unrealistic changes, shared assumptions and the representativeness of historical cases remain consequential.

Test reduction also requires evidence about future faults. [Shi et al. (2018)](https://doi.org/10.1145/3213846.3213875) analyzed 1,478 failed builds from 32 GitHub projects that ran their tests on Travis CI, using historical test failures and explicit mappings from failures to faults to assess the loss of detection after suite reduction. This provides a different empirical context from the GitHub Actions examples. A reduced suite that retains a conventional adequacy measure does not thereby establish that it preserves fault detection. The study's selected population and fault-mapping assumptions limit transfer; its observations are not a universal probability of regression escape or an authorization to retire a required test.

The retained Chapter 01 bibliography and appraisal distinguishes directly reviewed source portions from abstracts and leads that still require full methods review. For an external edition, complete those appraisals before treating these works as fully reviewed support. The lesson here is narrower: use complementary evidence and retain the design and population with the result.

## Fuzzing: testing with inputs nobody chose

*Added to the source on 23 December 2026, after edition v1.0.0; the acceptance review of that edition did not cover this section.*

The methods above judge code on inputs that someone selected. Fuzzing generates inputs, runs the code on each one and watches for behavior that should never occur. [Black, Guttman and Okun (2021)](https://doi.org/10.6028/NIST.IR.8397) include it in NIST's recommended minimum for developer verification, and note that such tools typically monitor only gross behavior such as crashes. In this chapter's terms, fuzzing supplies many challenges and a weak oracle, unless the author of the test supplies a stronger one.

Fuzz the code that reads data from outside: parsers, decoders, importers and request handlers. If a component has no such code, record that as the reason for not fuzzing it, so that the absence is a decision and not an oversight. Write one *fuzz target*, a small function that hands generated bytes to the code under test, for each entry point. The [libFuzzer documentation](https://llvm.org/docs/LibFuzzer.html) asks that a target tolerate any input, be as deterministic as possible and be narrow, with a separate target for each data format. It also advises starting from a varied set of valid and invalid samples.

A target that reports nothing may be quiet because the code is sound. It may also be quiet because the search never reached the fault, because the target cannot recognize a wrong result, or because the code refused every input before doing any work. The last two are defects of the target itself, and a constructed experiment shows how to detect them. A small record parser has two copies with one planted fault each. The first omits a header check and raises an unexpected exception. The second accepts a truncated value and raises nothing. Four targets each run 2,000 inputs (three valid samples and random edits of them) against the current parser, and up to 2,000 against each faulty copy. A target qualifies only if the current parser gives no finding, both faults are found and the parser accepted at least one input.

| Fuzz target | Accepted, of 2,000 | Header fault | Truncation fault | Qualifies |
|---|---:|---|---|---|
| Encodes the result again and compares it with the input | 52 | Found | Found | Yes |
| Watches for exceptions only | 52 | Found | Missed | No |
| Treats every error as a refusal | 52 | Missed | Missed | No |
| Adds a byte that the format does not allow | 0 | Found | Missed | No |

On the current parser all four targets were equally quiet. The planted faults alone refuse all three defective targets here, but only because the truncation fault lies behind the first check. The last target found the header fault although the parser never accepted any of its inputs. Had that been the only planted fault, nothing but the count of accepted inputs would have refused the target, and a test in the suite confirms it. The count is a low bar: 39 of the 52 accepted inputs are valid samples unchanged, and 13 are new.

The two uses of a target belong at different points in the pipeline. On each pull request, replay the saved samples. The replay is short and repeatable, and libFuzzer documents the same use of saved inputs as a regression test without fuzzing. Search for new inputs on a schedule, with a time limit. This is a choice, not a rule: Google's [CIFuzz](https://google.github.io/oss-fuzz/getting-started/continuous-integration/) also fuzzes each pull request, for 600 seconds by default. [Klees et al. (2018)](https://doi.org/10.1145/3243734.3243804) found that results can vary dramatically from run to run and with the starting samples. A clean search therefore describes that search. Report its duration, the inputs executed and the inputs accepted, and do not report it as an absence of faults.

Treat an input that exposes a fault as a possible vulnerability until it is understood. Keep it out of public logs, issues and artifacts; on GitHub, any signed-in user with read access to a repository can [download its workflow artifacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts). Report it through the project's private channel and fix the fault. Then add the input to the saved samples with the published fix, so that every later pull request replays it. In the experiment, each kept input fails on the faulty copy it came from and is correctly refused by the current parser.

One author wrote the parser, the faults and the targets, and stated the expected verdicts before the implementation. The generator is blind random mutation, not a coverage-guided engine, and has no time or memory limit for a single input. A real project should use a maintained engine for its language. The experiment says nothing about how often fuzzing finds faults or which tool is better. The [experiment](../../../proofs/bounded_fuzzing.py), its [tests](../../../proofs/test_bounded_fuzzing.py), the [recorded output](../../../proofs/results/bounded-fuzzing.json) and an [inactive workflow template](../../../workflows/39-bounded-fuzzing.yml) are kept with the reference collection.

## The cost of a mistaken assumption

Two tests may appear independent because they execute in different jobs, use different names or were written by different agents. The important question is whether their expected answers share a failure mode.

Consider a verifier for Euclidean division. For a nonnegative integer `n`, positive divisor `d`, quotient `q` and remainder `r`, the required relationship is:

$$
n=dq+r,\qquad 0\le r<d.
$$

The specified conditions uniquely determine the quotient and remainder. If two pairs satisfy them, subtracting their equalities yields $d(q-q')=r'-r$. The right-hand magnitude is less than `d`, so the integer quotient difference must be zero. The remainders must then be equal. A trusted implementation of division with remainder can therefore provide a distinct reference for this defined domain, subject to its runtime assumptions.

The actual constructed experiment in Chapter 01, E02a used a producer with a semantic predicate and two reported channels. It compared three portfolios: both channels checked against the producer's predicate, one checked against that predicate and one against a mathematical reference, and both checked against the reference. The same author created the fixtures and the reference; this was not an independent agent trial.

| Portfolio | Semantic faulty combinations detected | Median local duration |
|---|---:|---:|
| Both share producer predicate | 0 of 832 | 11.628 ms |
| Mixed reference and producer | 832 of 832 | 14.648 ms |
| Both compare against reference | 832 of 832 | 18.673 ms |

![Constructed detection and local duration comparison](../../figures/01-common-mode-oracle.svg)

The held-out partition contained 5,616 inputs. The four semantic mutations produced 832 faulty input/variant combinations, including 823 incorrect successes and nine incorrect rejections. The timing benchmark used 15 samples per portfolio over the stated workload. The medians are implementation-specific local elapsed durations, not general costs of independence. The reference defines truth in the constructed experiment; full reference agreement is consequently unsurprising when the reference is correct.

The mixed portfolio appears to provide all of the observed semantic detection for lower measured duration than the both-reference portfolio. Is that sufficient to remove the second reference comparison?

A later adversarial test, E02b, demonstrates why it is not. It combines semantic defects with changes to a reported channel. For `n=7, d=2, q=4, r=-1`, the equality holds, but the witness violates the lower remainder bound. A producer missing that bound reports a successful exit; a forced false structured result agrees with the reference. The mixed check compares the exit with the faulty predicate and the structured result with the reference. Both agree with their respective expected values, and the bad exit goes undetected. On the constructed combined-fault population, the mixed approach misses 832 faulty combinations that the both-reference comparison detects. No additional timing data were collected for that workload.

The apparent redundancy was conditional on the earlier fault population. A new failure model overturned it. This is not evidence that every verifier requires two reference comparisons; it is evidence that retirement decisions require a justified population and interaction model.

The concern is not restricted to AI-generated tests. [Knight and Leveson (1986)](https://doi.org/10.1109/TSE.1986.6312924) studied correlated failures in multiversion programming. A 2026 [preprint by Konstantinou, Tambon and Papadakis](https://arxiv.org/abs/2607.05139) reports 14% versus 25% fault detection under its selected faulty-code and independently generated test workflows. The underlying study's selected Python tasks, exclusion criteria and matching procedure constrain the comparison; the aggregate eligible-task denominators were not independently reconstructed, and the study was not reproduced here. Treat those values as reported study summaries, not a rate for all agents or proof of statistical independence. Different agents may share a specification, model, retrieval source or faulty assumption. A distinct reference may come from the same author. Independence must be investigated, not inferred from a head count.

![Reported fault detection of 25 percent with independent tests and 14 percent with faulty-code context, above a diagram in which one incorrect assumption feeds the implementation, unit tests and agent review, and a second diagram in which requirements, a reference model and real behavior feed a comparison](../../figures/01-assurance.svg)

*The two bars restate the preprint's reported summaries, not a rate for all agents: 25 percent versus 14 percent, an 11 percentage-point difference and a 44 percent relative decrease. The lower two panels are conceptual. When the implementation, its tests and its review share one source of expected behavior, their agreement can carry the same error. Sources with different origins can expose it only if their independence is demonstrated.*

## Separate the failure mechanisms before prescribing a fix

The Case A writer example is one manifestation of a wider problem. Other recorded repositories show how evidence can fail at different links in the chain.

| Recorded case | What the historical evidence establishes or reports | Lesson |
|---|---|---|
| Case B [case record] | Linking passed; production proof was refused for three of six roots. | Linking and proof acceptance are different obligations. |
| Case A [case record] | Linking passed; the proof child reportedly timed out. | Incomplete verification is not semantic rejection. |
| Case B [case record] and Case C [case record] | Reported verification rejection with successful process exit. | Test transport and consumer behavior separately from semantic rejection. |
| Case D [case record] | Reported 264 passing local Rego tests not invoked in CI. | Suite existence and execution on the acceptance path are distinct. |
| Case D [case record] | Reported valid output denied due to missing-field interpretation. | A useful verifier must preserve legitimate positive cases. |
| Case E [case record] | Reported installed upgrade/rollback identity collision despite supporting qualification. | Installed transition and recovery evidence can be distinct from source evidence. |
| Case B [case record] | Scoped documentation qualification with four executed and twenty skipped jobs, merged per historical receipt. | Scope and actual admission need evidence; no matched full-run comparator was established. |

These are purposively selected cases, not a common statistical population. The original case ledger records limitations and source links. Most of these failures were not freshly reproduced in Chapter 01; they motivate particular discriminating tests. The historical Case F [case record] account describes an anonymous consumer and an earlier simulation version. It remains anonymous, and it is not evidence about the current implementation.

### A worked investigation: correct classification versus actual qualification

The historical Case G classifier replay compares exact sources at Case G record and Case G record. Four underqualification cases were corrected among fourteen constructed Git fixtures. These involve mixed documentation and operational content, executable Markdown mode changes, executable Markdown additions and a symlink Markdown addition. Original source: ten correct routes. Corrected source: fourteen. The modeled pull-request API, same-author labels and local fixture boundary do not establish actual provider acceptance.

![Historical classifier replay](../../figures/01-classifier-replay.svg)

A second experiment isolates two safeguards in the corrected source:

| File-mode guard | Mixed-documentation guard | Correct decisions |
|---|---|---:|
| Off | Off | 10/14 |
| On | Off | 13/14 |
| Off | On | 11/14 |
| On | On | 14/14 |

![Factorial ablation](../../figures/01-assurance-ablation.svg)

The baseline here is the corrected Python implementation with both guards disabled, not the original JavaScript source. The count interaction is `14-13-11+10=0`. The file-mode and mixed-content guards recover three and one correct classifications on the selected cases. Zero interaction on this population is not evidence of statistical independence. In the fixed set-union model, overlapping detections yield nonpositive interaction; positive observed interaction would require changed mechanism or outcome assumptions.

The status-gate replay C12 exposes a different boundary. Seven inconsistent provider envelopes are refused; four valid scoped envelopes pass. A fifth passing envelope intentionally has exactly the same input as a successful full result, despite a hypothetical unsatisfied underlying obligation. The gate cannot distinguish identical inputs. This is a constructed information-boundary counterexample, not a live false-green exploit in the studied control. The gate may still be valuable for the evidence contract it actually enforces.

Taken together, these experiments show the importance of distinguishing conservative classification, actual invoked verification and the information consumed by the final decision. Improving one of those mechanisms does not automatically qualify the others. Chapters 3, 6 and 10 develop those boundaries further.

## Applying the method: review a proposed check retirement

A team proposes removing a required or apparently duplicate check to reduce pipeline duration. Before comparing cost, determine whether the check has an independently required role and whether the proposed replacement or removal preserves it. Authority to change a procedure is a separate question from the technical evidence.

For a read-only first pass, use the current approved repository revision and workflow records. Do not change a ruleset, dispatch hosted CI or remove a required job. Select one intended transition, such as qualification of a specific release artifact, rather than auditing every possible repository purpose at once.

Record these fields for the candidate detector and the existing baseline:

| Question | Evidence to collect |
|---|---|
| What must hold? | Applicable obligation, authority, intended subject and transition. |
| What actually runs? | Exact workflow, event, invoked command, inputs and condition. |
| What is expected? | Oracle and relevant fault/valid challenge cases. |
| What happened? | Actual run/attempt, semantic observation, exit or status and recorded effect. |
| Is evidence applicable? | Candidate/base identity, target environment, input closure and freshness. |
| What is the marginal contribution? | Distinct detected cases or other required evidence, including positive-control behavior and unknowns. |
| What would change? | Resource intervals, delay, maintenance, recovery, independence and binding obligations. |

A safe next step is to recover relevant historical faulty and fixed source pairs or use disposable local challenge fixtures. Compare the current portfolio with the candidate portfolio on the same cases. Retain missing execution as unknown, not as a zero or a pass. Include valid changes so that a detector that refuses everything cannot be mistaken for a useful verifier.

The conclusion should identify the exact evidence preserved, lost or unresolved. If a mandatory obligation would be lost, the lower-cost alternative is outside the feasible set for the proposed admission decision. If evidence is incomplete, retain an adequate existing protection or use an authorized safe hold while collecting the missing evidence; an inadequate incumbent is not a lawful admission fallback. A sound assessment can conclude that no change is justified.

The same review is useful when considering *adding* another check. Measure what it contributes over the existing portfolio and what it costs to maintain, investigate and operate. A distinct oracle might offer useful protection; a nominally new check that repeats a shared mistaken assumption might offer little new detection on the examined cases.

## Resource consumption is not the delivery clock

Consider an illustrative workflow with two independent jobs, each occupying an assigned runner for ten minutes. Suppose both start together and finish together with no additional waiting or overhead. The summed job durations are twenty runner-minutes. The elapsed duration of this simplified workflow is ten minutes. Neither quantity is an invoice, and neither alone measures the time required for the software to reach a user.

If we remove one of the jobs, summed runner duration falls to ten minutes. The simplified workflow still completes in ten minutes. The removal would reduce the measured assigned execution resource, not the elapsed workflow duration in this stipulated example. Whether the removed job was redundant or whether actual cash spending decreases remains a separate question.

This distinction becomes important in later chapters. When a pipeline optimization claims to save 50% of its runner work, ask what unit was measured and what changed at the decision or delivery boundary. See [Chapter 8, section 2](08-lifecycle-portfolio-economics.md#2-three-economic-views-of-the-same-activity).

## Evaluate the complete marginal cost

A resource improvement is useful evidence, but an engineering intervention has a lifecycle. Over a declared horizon `H`, use mutually exclusive categories such as acquisition, execution, maintenance, diagnosis, false blocking and coordination:

$$
C_H(S)=C_\mathrm{acquire}+C_\mathrm{execute}+C_\mathrm{maintain}
+C_\mathrm{diagnose}+C_\mathrm{falseblock}+C_\mathrm{coordinate}.
$$

Define the incremental cost of adding a detector as

$$
\Delta C_j(S)=C_H(S\cup\lbrace j\rbrace)-C_H(S).
$$

Only when incremental cost is positive, units are compatible and assurance is legitimately comparable does the descriptive ratio $\Delta A_j(S)/\Delta C_j(S)$ have the intended interpretation. It is not a universal optimizer. If the change improves every measured relevant outcome and reduces cost, it can dominate the comparator under the stated scope; if costs or relevant obligations are unresolved, there is no unqualified dominance claim.

For an illustrative intervention whose incremental acquisition and maintenance costs total 40 resource units and whose repeated executions cost 60 more, a 25-percentage-point increase on a fixed benchmark corresponds to 0.0025 benchmark fraction per resource unit. It does not identify an avoided incident or monetary return. A different benchmark weighting or an omitted maintenance obligation can change the comparison.

The historical Case B [case record] illustrates a tempting but invalid shortcut. Its retained job inventory records 88 executed jobs across two hosted workflows, 107,730 aggregate job-seconds, or 29.925 job-hours, with three skipped jobs excluded. A separate historical focused local regression reportedly ran in 16.6 seconds and detected a planted process exit-zero regression. The hosted campaign qualified substantially broader obligations. Dividing the aggregate duration by the focused local time would compare unlike assurance, not measure equivalent savings. The earlier Case B defect report and later regression are also different release lines; the regression is not automatically the original semantic fix.

An avoided-loss model must be tied to a credible counterfactual. For mutually exclusive scenarios `k`, a conditional starting expression is:

$$
B_j(S)=\sum_k p_k\ [p_\mathrm{escape,k}(S)-p_\mathrm{escape,k}(S\cup\lbrace j\rbrace)]L_k.
$$

Here `p_k` is the scenario probability in a defined exposure unit, $p_\mathrm{escape,k}$ the conditional escape probability, and `L_k` the expected consequence of escape, assumed invariant for this simplified model. If timing, exposure or consequences change between portfolios, the joint loss must be modeled instead. Do not count the same consequence in multiple cost categories. The research does not supply calibrated production probabilities or losses for these repositories. No actual ROI follows.

[Nguyen, Marchetto and Tonella (2013)](https://doi.org/10.1145/2491411.2491434) compared three automated oracle approaches using seven industrial application subjects, considering training effort, false alarms and detection of real faults. Their study motivates measuring acquisition and operating costs alongside assurance outcomes. Other maintenance studies appraised for the original work require contextual appraisal before transfer. Measure actual lifecycle cost and behavior rather than promise a particular savings percentage.

## When to retain, add or retire a detector

A portfolio decision is constrained before it is optimized. If a required independent review is binding, a cheap substitute cannot silently replace it. If the relevant product obligation is technical, it does not disappear merely because the policy omits it. If a detector's unique contribution is unknown, the absence of an observed unique fault is not evidence of redundancy.

A justified retirement decision identifies a comparable alternative with the necessary obligations, credible detector and oracle, valid execution context, faithful status and authorized evidence consumer. A justified addition identifies a material missing or unreliable evidence link and demonstrates that its new mechanism addresses it. Either decision can be wrong if the underlying mechanism or demand changes. Record an explicit reconsideration trigger, such as a new input dependency, target environment, authority requirement, previously undetected fault class or materially changed maintenance cost.

An engineer should not make this evaluation more elaborate than the decision requires. A recovered exact historical regression and its positive controls can be much more useful than a general analysis that never reaches actual execution. Reuse applicable existing evidence; commission new work when it could change the decision. Chapter 2 applies this same discipline to the frequency of qualification.

## Test your reasoning

**Exercise 1: Evaluate a detector.** In the four-case matrix, suppose C is removed. How many distinct cases remain detected? If C's only unique detection concerns truthful status propagation, what additional facts would you need before concluding that a different gate makes it redundant?

**Exercise 2: Respond to a false-green result.** A hypothetical generation job exits successfully after a refused write. A proposed fix retries every failure until a time limit. What distinction does that design overlook? Describe one adverse and two legitimate positive controls.

**Exercise 3: Interpret a reported improvement.** Two parallel ten-minute jobs become one ten-minute job. A dashboard describes the change as a 50% reduction in delivery time. Explain the correct resource and elapsed-time conclusions. What evidence remains necessary for a claim of lower cost at equivalent assurance?

**Exercise 4: Bound missing evidence.** Ten relevant equally weighted fault cases are fixed before evaluation. Seven are detected, one missed, and two did not execute. Calculate the identification bounds and explain why this does not authorize a portfolio with a missing mandatory check.

**Exercise 5: Challenge apparent independence.** Work through the Euclidean witness $n=7, d=2, q=4, r=-1$. With the lower-bound check removed and the structured report forced false, explain why the mixed oracle misses the error and what extra observation would distinguish it.

**Exercise 6: Compare mechanisms at the same boundary.** The local Case B regression took a reported 16.6 seconds; a broader hosted campaign occupied 107,730 job-seconds. Propose a defensible comparison for a decision to move one specific obligation to local verification. List what would prevent an equivalence claim.

**Exercise 7: Simplify without losing an obligation.** In the constructed division experiment, removing the reference comparison from the full portfolio changed no decision. A colleague proposes removing the bounds check as well, because its removal contribution in the full portfolio is also zero. What does the experiment show, and what would you need before accepting a similar simplification for a different obligation?

[Worked solutions and feedback](../practice/01-assurance-solutions.md)

## Engineering takeaway

An effective assurance portfolio does not maximize the number of successful checks. It supplies relevant, applicable evidence for the obligations of a defined transition. Investigate the incremental contribution of a check, its actual outcome and its costs before changing that portfolio. Preserve the limitations of the evidence and the authority governing the decision.

The next chapter asks a different question: even when the necessary verification work is known, how frequently should it be repeated, and what happens when we defer or group it? [Chapter 2: Qualification cadence](02-qualification-cadence.md) · Full research.

## Evidence and further study

- Research Chapter 01, v0.9.1 and claim qualification.
- Chapter 01 bibliography, original synthetic matrix and enumeration. The four-case matrix above is newly constructed for instruction and is not that original dataset.
- Case A [case record], Case A record, and the E10.8 exact-source receipt.
- Chapter 08 lifecycle economics and Chapter 09 procedural efficacy for costing and legitimate mechanism substitution.
- The constructed detector-overlap experiment, its pre-registration and result receipt ([issue #9](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/9)), and the [local reproduction procedure](../../../docs/reproduction.md).

Its seven exercises are proposed formative assessments with bounded worked answers; actual reader comprehension and native acceptance remain unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 1](../practice/harbor-dispatch-case.md#1-assurance-establish-what-each-detector-contributes) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#1-assurance). [Laboratory 1](../practice/labs/assurance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
