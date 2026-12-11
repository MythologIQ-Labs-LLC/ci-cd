# Chapter 10: Evaluating an engineering control: a methods illustration

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Qualified human technical and editorial review required before final publication; final publication not authorized.*

*Constructed methods illustration; no product-specific empirical effectiveness claim.*

**What you will learn:** evaluate an engineering advisory procedure against its actual incumbent and simpler alternatives; distinguish demonstrated behavior from declared capability; challenge dependency, execution and evidence boundaries; design a reproduction of a reported failure and correction using authorized inputs, without inventing causal savings; and choose among retention, simplification, supplementation, replacement and no change.

This chapter uses constructed decision scenarios to illustrate an evaluation method. No observation here establishes the efficacy, comparative superiority or adoption of an identifiable control. The approved development-interest disclosure appears in the [preface](../front-matter/preface.md); independent evaluation remains necessary before making a product-effectiveness claim.

The preceding nine chapters examined the properties that a trustworthy delivery system must preserve. This final chapter applies those principles to the evaluation method itself. An assessment should meet the same evidentiary standards it demands of other systems.

## What an advisory control can establish

An advisory control is a decision aid: it helps an engineer identify obligations, examine evidence and compare possible actions. Advice is not verification, and verification is not authorization. The conceptual boundary below is a generic teaching design, not an inventory of a particular implementation.

### Three layers with different responsibilities

| Role | Purpose | Limitation |
|---|---|---|
| Decision aid | Propose questions or routes | Cannot establish actual effect by recommendation alone |
| Evidence producer | Execute applicable checks and report results | Requires valid inputs, oracle and custody |
| Decision authority | Evaluate evidence and authorize or refuse action | Must establish applicable policy and current authority |

~~~mermaid
flowchart TD
  A[Identify objective and obligations] --> B[Compare eligible routes]
  B --> C[Execute applicable checks]
  C --> D[Assess evidence and authority]
  D --> E[Authorize or hold]
  E --> F[Observe actual outcome]
~~~

*Generic decision and effect boundary; not a deployed service map.*

### How an investigator invokes the mechanisms

Define the intended subject, applicable obligations, incumbent and authority. Identify the exact evidence needed for the proposed action. A decision aid may organize this investigation without executing a check or approving a transition.

## Design a fair evaluation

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

Use this method as the reading spine: sections 1–2 establish the evaluation boundary; 3–6 challenge generic mechanisms; 7 illustrates a bounded correction; 8 compares constructed costs; 9 examines interpretation; 10 returns to the decision. The worked examples preserve the difference between a property of the tested component, the contribution of the procedure, and the actual delivered outcome.

## 1. An improvement that did not deliver the artifact

In the fictional refusal scenario from the introduction, an operation reports success despite a refused effect. A stipulated correction reports refusal and stops unproductive repetition while preserving legitimate success. A contrasting fictional scenario has a technically eligible alternative but no established economic advantage. Neither scenario is a historical observation or measures the causal contribution of a decision aid.

## 2. Establish what is actually being evaluated

Evaluate functions rather than a package inventory. Separate the advisory recommendation, the validity of evidence, the actual executed behavior and the authority that controls the effect. The assessment must identify the particular boundary being tested, an adequate comparator and the permitted scope of inference. A mention of a method or a declared capability does not establish use, correct installation or effectiveness.

## 3. Discovery: a complete declared graph can still be incomplete

Chapter 3 distinguishes semantic discovery from traversal. In this constructed scenario, a file classified as documentation is actually consumed by a verifier. The registered obligations omit that consumer.

| Constructed route | Logical outcome under the stipulated fault |
|---|---|
| Selective execution with incomplete map | Fault missed |
| Full execution with incomplete inventory | Fault missed |
| Complete applicable inventory and discriminating oracle | Fault detected |

A corrected mapping can route the work appropriately without correcting the underlying fault. A healthy input should also pass a discriminating oracle. These are logical controls, not reported product test counts.

### Challenge a routing decision

Challenge unknown and malformed input, changes that affect multiple consumers, and valid changes that need no wider execution. If a caller supplies a policy, establish whether that policy is authorized and applicable. A classification cannot establish that its recommended route actually ran.

~~~mermaid
flowchart LR
  S[Changed input] --> M[Declared route]
  S -. Omitted influence .-> C[Actual consumer]
  M --> Q[Registered checks pass]
  C --> F[Actual consumer fails]
~~~

*Constructed counterexample to inference from an incomplete dependency map.*

## 4. Source inspection: structure is not execution

A workflow has a source representation, an effective interpretation and actual runtime behavior. A static check can establish useful facts about the first without establishing the other two. Construct a test whose expected assertion exists in source but is unreachable. A literal inventory may find the assertion; only a discriminating executed fault can establish the intended behavior. Compare a healthy control, a reachable detector and the unreachable variant. Duplicate keys, unsupported syntax or opaque commands require explicitly bounded interpretation rather than a false success.

### Refusal can be the correct result

A parser that explicitly refuses a valid construct outside its supported domain has not demonstrated a defect in the workflow. A specialized report-producing tool may be useful without itself enforcing admission. Establish the source and execution boundary before acting on its result.

## 5. Bind execution to the subject it is supposed to verify

In a constructed example a faulty candidate is identified correctly, but a check consumes a separate healthy directory. A success receipt can then describe the wrong input. Exact-root equality may reject this case while also excluding legitimate subdirectories. Test actual consumed inputs, authorized working locations, generated files and isolation rather than assuming one universal path rule.

### A receipt can be internally consistent and externally untrue

Construct positive and adverse receipts that vary subject, command, producer, freshness and authority. A syntactically plausible duration need not be a measured duration. An admissible consumer must establish identity, actual input, detector, custody and current authority. Structural validation cannot authenticate every well-formed claim. The exercise is a method design, not a report of a particular receipt interface.

## 6. Locate defects at the actual component boundary

Consider a constructed evaluator that produces an invalid result despite reporting success, and a separate boundary that refuses the same invalid result. Check the report schema and semantics as well as exit status. An invalid or absent report cannot establish successful evaluation. The defect belongs to the demonstrated interface; it does not establish that every consumer exposes it. Test the actual reachable path before proposing a repair. The hypothetical distinction teaches scope, not the performance of a particular tool.

## 7. Design a discriminating test and preserve valid outcomes

Use an explicitly constructed terminal-refusal example. Prespecify valid no-change, permitted effect and refused effect; verify both the reported disposition and actual state. A bounded correction should stop retrying a terminal refusal while retaining legitimate success. A local fixture would not establish the behavior of a real external authority.

| Constructed scenario | Incorrect design | Desired design |
|---|---|---|
| No change | Legitimate no-op | Legitimate no-op |
| Authorized effect | Effect observed | Effect observed |
| Terminal refusal | False success | Failure reported; no effect |
| Repeated terminal refusal | Unproductive retry | Stop and report refusal |

### Interpret a constructed outcome comparison

A historical comparison would need matched subjects, authority, status, execution intervals and outcome denominators. An observed reduction in assigned duration need not establish an avoided bill, labor saving or delivered output.

For a **constructed arithmetic example only**, suppose earlier jobs total 12,000 seconds across four observations and later jobs total 3,600 seconds across three observations.

$$
\bar t_\mathrm{before}=\frac{12000}{4\times60}=50,\qquad
\bar t_\mathrm{after}=\frac{3600}{3\times60}=20.
$$

The stipulated difference is 30 minutes per job (60% relative reduction). These values illustrate the estimator, not historical measurements, and do not establish causal or billed savings. If authority differs between compared groups, analyze the groups separately.

## 8. Does the intervention pay for itself?

Use the economic method from Chapter 8 rather than convert a descriptive contrast into a general return on investment.

Let N be offered events, f the fraction involving the relevant terminal refusal, a the attributable fraction of the stipulated difference d, v the compatible value per assigned minute and K the incremental future cost including the necessary upkeep and transition. A constructed conditional net value is:

$$
B=Nfad v-K.
$$

A reported constructed sensitivity exercise yielded positive, tied and negative modeled values. The harness is not included. The unweighted grid is not a probability distribution. No parameters are estimated for a real deployment.

For a constructed illustration, use N=100, f=0.2, a=0.5, d=30, v=1 and K=100 compatible units. The conditional net is 200 units. At a=0, the same proposed cost produces −100. These values are stipulated rather than historical estimates. A favorable descriptive contrast can support investigation without establishing attributable return.

A separate constructed strategy example shows that a lower-runner-time option may cost more after maintenance. Candidate ranking for further experiments is not a lifecycle verdict.

### Compare the smallest adequate mechanism

The second sensitivity model stipulates equivalent required obligations and three illustrative cost functions. Let C count complex events among N, and M be additional broad-method maintenance.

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

The model is a sensitivity exercise, not a measurement of the cost of an advisory control or empirical assurance equivalence. The original model campaign is not reproducible from this edition; reproducible arithmetic does not validate the economic assumptions.

The real comparison must measure complete offered scope, actual resource use, billing, labor and agent effort, diagnostic benefit, repair, maintenance, transitions, delay and product outcomes. A narrow fix may deliver better value than the broader method; the broader method may discover a dependency or control gap that a narrow script cannot. Do not assume either.

## 9. Can an operator interpret the result?

A structurally accurate report can still mislead its consumer. A successful static check may be mistaken for permission; a refusal to interpret unsupported input may be mistaken for a product defect. A proposed comprehension study would compare equivalent information presented in different ways, with balanced positive and adverse decisions, randomized order, and independent adjudication. No such study is reported as completed. Measure correct next actions, false admissions, unjustified holds, evidence verification and actual effort rather than favorable opinions about the decision aid.

## 10. Apply the method to an advisory control

The decision criteria supply a conditional framework, not an adopted policy.

| Possible disposition | Evidence needed |
|---|---|
| Retain incumbent unchanged | Applicable assurance and actual outcome established; no defensible incremental improvement |
| Retain advisory guidance | Distinct diagnostic or coordination contribution, usable interpretation and justified overhead |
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

Possible comparators include native rules, manual engineering, narrow scripts, static analysis and evidence-bound verification. This illustration does not rank commercial or agent-based products.

### What the illustration establishes

The constructed scenarios illustrate necessary evaluation distinctions. They do not establish observed efficacy or defect prevalence for a particular implementation. No comparative endorsement, adoption or automatic cutover follows.

## 11. Test your reasoning

**Exercise 1. Find the missing obligation.** A documentation change is consumed by an executable test absent from the registered map. Both targeted and full registered routes pass. What has been established, and what must be corrected before admitting the candidate?

**Exercise 2. Interpret the classifier.** The corrected mapping selects full qualification, while the actual consumer still fails. Has the product defect been repaired? What evidence is needed next?

**Exercise 3. Distinguish source and execution.** Assume the workflow and manifest agree with the pinned source, but an opaque command has not been executed and a test assertion is unreachable. The static check passes within its stated scope. What can it establish, and what discriminating test is needed?

**Exercise 4. Bind the actual work.** Assume a check verifies the identity of a faulty candidate, but executes against a separate healthy directory and reports success. A proposed rule requiring exact root equality also rejects a legitimate subdirectory. What evidence would establish actual input binding without excluding valid work?

**Exercise 5. Preserve defect scope.** In a constructed example, an evaluator reports success with an invalid result, but a separate consumer boundary refuses that input. What can you infer about each interface and what should a product remediation proposal establish?

**Exercise 6. Interpret refusal.** In a constructed fixture, attempts fall from four to one and the corrected script reports failure rather than success. Calculate the attempt reduction. What outcome has improved and what has not? These are instructional values, not historical measurements.

**Exercise 7. Interpret the cohort.** Using the constructed arithmetic example above, calculate the mean difference and relative reduction. Explain why neither is a causal or billed saving, and why a comparison with different authority conditions should be analyzed separately.

**Exercise 8. Evaluate alternative cost.** For 100 events, 20 complex, compute the manual, narrow and broad model costs at M=0 and M=100. What changes if the narrow mechanism lacks a mandatory detector?

**Exercise 9. Test comprehension.** Design two balanced tasks for a reader presented with a successful static check or an explicit refusal to interpret unsupported input. Identify correct and incorrect next actions, and explain why the author answering those questions does not constitute independent reader validation.

**Exercise 10. Make a bounded recommendation.** An actual incumbent meets its obligations, a proposed replacement has a favorable model but no matched native outcome or maintenance evidence. Choose a disposition and identify one observation that could change it. Repeat for an incumbent with a demonstrated mandatory failure.

**Exercise 11. Design a fair assessment of an engineering control.** Choose a real or constructed engineering control, define a required proposition and the actual incumbent, then identify a narrower candidate and a no-change comparator. Specify positive and adverse tests before running them, including at least one false-hold control. State the producer/authority and consumer-effect evidence required, a defensible cost denominator, and what finding would make you retain the incumbent. Distinguish your author-side result from independent qualification.

[Worked solutions and feedback](../practice/10-control-evaluation-solutions.md)

## Engineering takeaway

The standard of evidence for an optimization method must be the same as the standard it applies to other systems. A useful classification is not a qualified change; a valid structural receipt is not an authenticated execution; a correctly reported refusal is not delivery; fewer attempted operations are not a measured financial return.

The goal is a reliable investigation that can establish whether a decision aid, a simpler mechanism, a specialized tool or no change best serves the engineering objective.

The [integrated synthesis and decision framework](../practice/integrated-decision-framework.md) connects these findings into a practical method. Product implementation, control adoption and publication each require separate evidence and authority; the manuscript authorizes none of them.

[Chapter 9](09-procedural-efficacy.md) · [Contents](../README.md)

## Evidence and further study

The constructed illustrations and exercises can be evaluated on their stated assumptions.

Independent adjudication, full installed and native behavior, representative diagnostic effectiveness, actual lifecycle economics, recurrence, reader comprehension and delivered outcomes remain open. A research result does not authorize changes to policy, implementation, release or deployment.

## Continue the practical thread

Apply [Harbor Dispatch decision 10](../practice/harbor-dispatch-case.md#10-capstone-choose-the-control-you-actually-need) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#10-capstone). [Laboratory 1](../practice/labs/assurance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
