# How to read and use this book

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*


This book assumes basic familiarity with source control, automated tests and the purpose of CI/CD. Git and GitHub Actions are used in several examples, but the reasoning is intended to transfer where the relevant obligations and platform contracts permit.

The book can be read sequentially or consulted by engineering problem. Read the introduction first so that development, qualified delivery, verified deployment and realized value are not confused when interpreting later examples.

If you are new to CI/CD, read the [end-to-end example](../reference/end-to-end-example.md) next. It carries one small change through build, qualification, delivery and deployment, runs offline, and shows bad changes being stopped at three different points: by a failed test, by a deployment precondition and by readback of the target. The [foundations coverage map](../reference/foundations-coverage.md) then shows where each foundational topic is treated in the book, and which topics it leaves to an introductory text.

## Choose a reading path

| If your immediate problem is... | Read first | What you should be able to do |
|---|---|---|
| New to CI/CD, or unsure how build, qualification, delivery and deployment differ | The introduction, then the [end-to-end example](../reference/end-to-end-example.md) | Follow one change through each step and name the evidence that each step produces. |
| Too many checks, unclear test value or false success | Chapters 1 and 3 | Map obligations to evidence; identify overlapping checks and hidden dependencies. |
| Slow verification or expensive repeated work | Chapters 2, 5 and 8 | Compare cadence, orchestration and cost without weakening required evidence. |
| AI-assisted development producing more work than the system can handle | Chapters 4 and 7 | Separate unique delivered scope from attempts and identify the relevant constraint or outcome. |
| Moving verification between local and hosted environments | Chapters 3, 6 and 9 | Establish applicability, target equivalence and legitimate authority for the proposed route. |
| Choosing or replacing a CI management mechanism | Chapters 1, 8, 9 and 10 | Compare the incumbent and alternatives at equivalent obligations and justified lifecycle cost. |

All ten chapters are available in the [contents](../README.md), with the companion, exercises and source reading list.

The [integrated decision framework](../practice/integrated-decision-framework.md) connects these routes into a single practical method.

For a continuous learning path, follow the [Harbor Dispatch case](../practice/harbor-dispatch-case.md) and make each of its ten decisions after reading the corresponding chapter. The [worked decisions](../practice/harbor-dispatch-solutions.md) provide feedback; the case is fictional, not an empirical study.

The [first executable laboratory](../practice/labs/assurance.md) lets you investigate evidence reuse and its failure boundaries offline using Python's standard library. The expected output includes a deliberately exposed false admission; it is not a production implementation.

[Laboratory 2](../practice/labs/cadence.md) compares batch formation, finite workers, early diagnostic work and queue capacity using separate virtual models.

[Laboratory 3](../practice/labs/environment.md) compares actual local executable archive behavior, byte identity and the consumer oracle under deliberately varied inputs and runtime conditions.

[Laboratory 4](../practice/labs/recovery.md) distinguishes containment, route restoration and verified recovery. [Laboratory 5](../practice/labs/governance.md) exercises stale decisions, revocation and duplicate local effects. Both use disposable SQLite databases.

Use the [subject index](../reference/subject-index.md) for topical navigation, and the [consolidated bibliography](../reference/bibliography.md) to locate attributed public literature and platform references. These finding aids do not certify source quality.

## Work through the learning material

Each chapter begins with an engineering question and develops the concepts needed to answer it. Work through the explanatory example before the mathematical generalization where possible. Use the retained public references when an assumption, result or mechanism requires closer examination; identifying case records are withheld.

The practical material is organized around decisions rather than isolated definitions. For a worked case, ask what outcome was intended, what was directly observed, what conclusion follows, and what could contradict it. For a practical exercise, write down your own disposition before opening the worked solution. A sound response should identify its assumptions, distinguish missing from negative evidence and explain why its proposed next action is appropriate.

### Chapter exercises and feedback

| Chapter | Practice | Feedback |
|---|---|---|
| 1 | [Chapter 1 exercises](../chapters/01-assurance-opening.md#test-your-reasoning) | [worked solutions](../practice/01-assurance-solutions.md) |
| 2 | [Chapter 2 exercises](../chapters/02-qualification-cadence.md#10-test-your-reasoning) | [worked solutions](../practice/02-cadence-solutions.md) |
| 3 | [Chapter 3 exercises](../chapters/03-change-propagation.md#10-test-your-reasoning) | [worked solutions](../practice/03-invalidation-solutions.md) |
| 4 | [Chapter 4 exercises](../chapters/04-agentic-development-saturation.md#11-test-your-reasoning) | [worked solutions](../practice/04-saturation-solutions.md) |
| 5 | [Chapter 5 exercises](../chapters/05-pipeline-complexity.md#11-test-your-reasoning) | [worked solutions](../practice/05-complexity-solutions.md) |
| 6 | [Chapter 6 exercises](../chapters/06-execution-environment-equivalence.md#11-test-your-reasoning) | [worked solutions](../practice/06-equivalence-solutions.md) |
| 7 | [Chapter 7 exercises](../chapters/07-product-quality.md#11-test-your-reasoning) | [worked solutions](../practice/07-quality-solutions.md) |
| 8 | [Chapter 8 exercises](../chapters/08-lifecycle-portfolio-economics.md#11-test-your-reasoning) | [worked solutions](../practice/08-economics-solutions.md) |
| 9 | [Chapter 9 exercises](../chapters/09-procedural-efficacy.md#11-test-your-reasoning) | [worked solutions](../practice/09-governance-solutions.md) |
| 10 | [Chapter 10 exercises](../chapters/10-engineering-control-evaluation.md#11-test-your-reasoning) | [worked solutions](../practice/10-control-evaluation-solutions.md) |

Use a disposable local repository for applicable experiments, or conduct read-only inspection of existing evidence. Do not dispatch hosted CI, change branch protections, alter mandatory controls or deploy a change merely to follow an exercise. Those actions require the actual repository's legitimate authority and applicable safeguards.

The book does not require an elaborate procedure when a focused test can answer the question. A proposed recipe should identify its scope, prerequisites, expected result and verification step. An unexecuted example is labeled illustrative, not a verified operational procedure.

## Interpret the evidence

Use the following evidence categories throughout the book. They describe what kind of support a statement has, not a single ordinal score. A direct historical record may be stronger for an observed event than a local replay, while a controlled replay may be more informative about a particular mechanism. Neither automatically establishes a general causal effect. In this edition, historical means a real-project record or report; a constructed scenario is stipulated or deliberately generated, not an observed project event. A reported same-author experiment is neither independent validation nor a reproducible exercise unless its inputs, harness and outputs are included. The term original research refers to the author’s underlying research corpus, not external or independent validation.

| Evidence presented | Appropriate interpretation |
|---|---|
| Analytical result | A property established under stated assumptions and definitions. |
| Constructed example or mutation | A demonstration of a mechanism or counterexample, not an estimate of real-world frequency. |
| Exact-source local replay | An observation about the specified source, inputs and environment. |
| Direct historical record | An observation within its recorded identity, time and custody; not automatically causal. |
| Historical or scholarly report | What a source reports; appraisal and reproduction status matter. |
| Recommendation | Conditional guidance derived from relevant evidence, not automatic policy or authorization. |
| Unknown or incomplete outcome | A question not established by the available evidence; neither success nor failure unless the relevant decision contract defines a hold or refusal. |

Negative and null findings matter as much as positive findings. A repeated same-author experiment can improve reproducibility, but it does not establish an independent evaluator. A passing result may establish only the tested property, not overall software correctness.

## Read the mathematics and figures

Variables and units should be defined before use. Identify the population, baseline and assumptions before interpreting a fraction or comparing quantities. A fraction of deliberately planted faults detected is not a probability that a deployed product is correct. A sum of job durations is not elapsed workflow time or an invoice. A constructed curve or diagram is not observed telemetry.

Where a result depends on a specific version, environment or provider contract, check the available evidence and applicable platform contract before acting. Use the [glossary](../reference/glossary.md) and [mathematical notation index](../reference/notation.md) to distinguish terms and locally overloaded symbols. The chapter definitions specify the model and its assumptions.

Chapter 8 separates its decision-oriented narrative from the [technical evidence companion](../reference/08-evidence-companion.md), which summarizes reported controlled findings, including adverse outcomes, and explains provider-record interpretation. The companion does not provide the original measurements or independent verification of the reported effects.

## Disclosure and evidence access

Case identities and original source locators are withheld. Historical measurements, experimental results and methodological limitations are retained in the restored research narrative. Final disclosure and rights acceptance remain pending. The original records and a transformation ledger remain in restricted custody. Constructed exercises and reported experimental results must not be pooled with historical observations. No substitute measurement is presented as an observation. Publication and independent review remain pending.

[Preface](preface.md) · [Introduction](introduction.md) · [Chapter 1](../chapters/01-assurance-opening.md) · [Contents](../README.md)

## Reproduction boundary

The five included executable laboratories reproduce their own constructed teaching outputs, not chapter experiment campaigns. No reported historical chapter experiment campaign is reproducible in full from this edition, and neither is a constructed campaign unless its experiment is retained under `proofs/` at the repository root, where it reproduces its own retained output. Treat the other results as reported, not independently verified from the edition; the worked arithmetic and laboratory fixtures can be checked separately.
