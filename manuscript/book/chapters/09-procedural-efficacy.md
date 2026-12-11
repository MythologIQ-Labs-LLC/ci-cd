# Chapter 9: Procedural Efficacy and Governance

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Qualified human technical and editorial review required before final publication; final publication not authorized.*

*Evidence note: the reported chapter experiments cannot be reproduced from the supplied materials. Worked calculations and separate instructional laboratories can be checked directly.*

**What you will learn:** classify technical and procedural obligations without inventing authority; distinguish an observation, a qualification verdict, a decision and an enforced effect; evaluate exceptions and policy changes; assess the marginal contribution of review; and simplify governance without discarding necessary safeguards.

Chapter 8 established that economic comparisons begin with eligible alternatives. This chapter explains what makes an alternative eligible and how to investigate whether the governing procedure actually contributes to its intended outcome. The decision framework describes how to evaluate policy; it does not establish binding authority.

## 1. A successful check that did not answer the required question

In a fictional scenario, stipulate that a check reports a different identity than a retrieved admission policy and that admission subsequently occurs. The stipulated events establish neither a permanent obstruction nor an unauthorized bypass. The effective rule and authority at the transition would need to be verified.

The distinction matters because a technical correction and a governance correction may solve different problems. If the jobs establish the intended native acceptance properties but the required context names are wrong, repairing the mapping may be appropriate. If an apparently redundant context establishes a distinct required proposition, deleting it can weaken admission. Before choosing either action, determine what the rule requires, why it exists and who can legitimately change it.

The question for the rest of this chapter is how to connect a procedure’s legitimate authority to its actual engineering contribution.

## 2. Classify the obligation before choosing the mechanism

An obligation is a property or condition that must be established for a defined outcome. A mechanism is how a system observes, establishes or enforces that property. They are not interchangeable.

Distinguish five classifications. More than one can apply to a single requirement.

| Classification | Question | Example |
|---|---|---|
| Technical necessity | Would the required invariant or outcome fail without it? | An all-or-nothing update for a durable transaction |
| Binding procedural necessity | Does applicable current authority require the condition or a particular mechanism? | Two qualified release approvers under an applicable rule |
| Platform or environment constraint | Does the actual execution or admission environment impose it? | A native ABI or required provider context |
| Discretionary convention | Can the authorized owner replace it without losing a required property? | A preferred report format |
| Unknown or mixed | Is authority, scope, interpretation or applicability incomplete or conflicting? | An inaccessible policy endpoint or expired delegation |

Consider three stipulated teaching cases.

First, an application must not record a successful transfer while losing the corresponding durable state. Even if no policy document mentions atomicity, the invariant remains technically necessary. The implementation need not use a particular database transaction if another adequate mechanism can establish the invariant.

Second, a legitimate owner requires two qualified people to approve a release. A single reviewer may be able to detect the same technical defect. That does not authorize replacing the required two-person procedure. The particular decision requirement remains binding until it is legitimately superseded.

Third, a report uses a particular prose template merely by preference. The owner confirms it can be replaced and no required evidence field depends on its formatting. A simpler report can be a valid comparator.

The third case is not a model for the second. Unknown authority is not evidence of discretion. A valid waiver of a formatting approval does not create a missing technical result. A technical result does not confer permission to mutate protected state.

For a consequential obligation, recover its intended property, source of authority, version and effective time, scope, subject, consumer and consequence of omission. Establish whether the authority requires a particular mechanism or allows alternatives. The teaching cases are stipulated examples, not a measured classification accuracy or interrater study.

## 3. Separate procedure completion from engineering effect

A useful governance mechanism answers a particular question. A status indicator, a review, an automated policy report and a protected write can serve different roles.

~~~mermaid
flowchart TD
  O[Applicable obligation] --> M[Verification mechanism]
  M --> R[Observed result]
  R --> V[Applicable evidence]
  V --> D[Authorized decision]
  A[Current legitimate authority] --> D
  D --> E[Enforced effect]
  E --> U[Verified intended outcome]
  R -->|Invalid or missing| H[Hold or corrective action]
  V -->|Stale or insufficient| H
  D -->|No authority| H
~~~

*Conceptual distinction between evidence, authorization and actual effect. Not a proposed mandatory orchestration architecture.*

At each boundary, ask what has actually been established. A completed assessment does not necessarily establish qualification. Qualification is not necessarily an approval. Approval may not be consumed by the mechanism that commits the effect. The committed effect may not achieve the intended user outcome.

### Read the provider's status contract

The retained [GitHub protected branch documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [required-check guidance](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks) distinguish successful, skipped and neutral outcomes from cases in which a workflow never runs and a required check remains pending. They also discuss source identity, latest-commit requirements and stale approval behavior. These are research-date provider contracts, not verified effective settings for every repository.

A partial inventory of admission requirements is not a complete effective configuration. Written governance and provider settings answer different questions; neither an incomplete inventory nor a rule’s text alone establishes actual enforcement.

For example, a hypothetical returned roster containing no approving review would not prove that a stale approval was accepted. An authorized decision could be recorded outside that roster. Establish the effective rule and exact-subject authority before judging admission.

This is precisely the discipline required when auditing a control system: a missing record may justify further investigation or a hold, not an invented conclusion.

## 4. Distinguish valid-empty from invalid or unavailable

Consider a generic failure mode: an analyzer returns an empty findings list for an invalid input as well as for a valid input without findings. A consumer needs a distinguishable validity disposition, even when the result list is empty. This illustrates a control boundary, not a claim about a particular product.

| Observation | Legitimate interpretation |
|---|---|
| Valid supported configuration, no findings | No risks identified by this detector in the supplied scope |
| Invalid or unsupported input | No valid assessment established |
| Unavailable input | Assessment cannot be completed from the supplied source |
| Valid input with findings | Investigate the specific detected conditions |

A hypothetical consumer that infers verified status from an invocation count or an empty response without checking validity has not established a successful assessment.

A valid-empty positive control matters: a useful detector should not be discarded because its result contract needs refinement. Check installed behavior separately from a source-level hypothesis.

A candidate correction would preserve risk findings while representing invalid, unavailable, valid-empty and findings-bearing results separately. Verify the actual implementation before claiming this correction works.

This distinction also applies to execution records. An empty returned job roster can be a valid observation of the provider response while remaining insufficient evidence that a mandatory detector ran or that actual cost was zero. A negative timestamp interval in an otherwise successful attempt prevents complete timing accounting without, by itself, invalidating the provider’s reported semantic conclusion. Keep data validity, proposition validity and admission authority separate.

### Test the decision, not merely the status

The constructed admission experiment compares four decision predicates on 21 stipulated cases.

| Predicate | False admissions | False holds |
|---|---:|---:|
| Status-based | 18 | 1 |
| Advisory-based | 15 | 2 |
| Rigid | 1 | 2 |
| Scoped | 1 | 0 |

These are 84 decisions against a same-author expected-action table. They are not false-acceptance rates for actual products. The scoped mechanism retains an important counterexample: an indistinguishable compromised oracle can defeat it. A red-status alternative can be eligible only if separately sufficient technical evidence exists and every binding procedural requirement is satisfied, including any legitimately authorized amendment or exception required for that mechanism; changing a status by itself cannot make it so.

A procedure that refuses everything would avoid some false admissions, but it also prevents valid work from proceeding. Governance must be assessed against both positive and adverse outcomes, including legitimate exceptions and a compromised evidence source.

## 5. Exceptions are narrower than permission

A valid exception modifies an applicable obligation only within the authority that can grant the exception. It does not turn an incorrect artifact into a correct one or change a platform contract by declaration.

For a constructed decision, let T represent sufficient evidence of the required technical invariants, A the known legitimate current authority, P fulfillment of all remaining binding procedural obligations, D an authorized decision for the actual subject and target, and F the applicable freshness and effect-boundary conditions. A simplified eligibility predicate is:

$$
E=T\land A\land P\land D\land F.
$$

An exception may legitimately change a specified part of P. It does not independently establish T, A, D or F. If conflicting policy applies, determine precedence under the actual governing composition rather than assume either a permit-overrides or a deny-overrides rule.

A scoped exception should identify the specific waivable obligation, exact subject and target, purpose, authorized issuer or delegation, effective period and current revocation generation. Other required properties remain in force. These conceptual conditions do not mandate a new token service where an existing authorized decision mechanism is sufficient.

The exception experiment exercised actual HMAC verification and local SQLite effects for 22 cases and three predicates, twice.

| Predicate | False admissions | False holds |
|---|---:|---:|
| Exception presence | 16 | 0 |
| Rigid | 1 | 3 |
| Scoped | 0 | 0 |

The scoped predicate matches the original finite fixture labels. It does not establish general exception security. The subsequent adverse harness deliberately challenges what the original fixture missed: an unknown issuer triggers a KeyError without an effect, ordinary repeated effects can duplicate, and a token created using the trusted key is indistinguishable when the key holder's intent is illegitimate. The exception nonce does refuse replay.

The remediation experiment preserves all 22 original dispositions and adds eight scenarios. It introduces typed holds for unknown issuer and malformed epoch, refuses missing or duplicate effect identities, permits distinct authorized effects, preserves exception nonce refusal even under another effect identity, and rolls back on a local audit constraint failure. Trusted-key compromise remains an adverse admission. Two separate Python processes reproduce the output.

The controls use known keys, supplied trusted state and time, fixed subject and target, one delegation level and a local in-memory database. The effect identity is supplied by the host and is not signed by the exception token. The experiment does not establish untrusted outer-state validation, general delegation security, distributed exactly-once behavior or production authorization.

The lesson is to identify the scope of each control. Authentication, replay resistance, legitimate intent, effect deduplication and audit integrity are different properties.

## 6. Governance must survive changes in time and state

A legitimate authorization can expire before an intended effect is committed. A policy can change and later return to the same text. A candidate head can move away and back. These ABA patterns demonstrate why comparing only the visible value can be insufficient.

The policy lifecycle experiment uses two real SQLite connections and seven deterministic interleavings per mechanism. It compares initial preflight alone, a version recheck and full-state plus epoch recheck.

| Mechanism | Invalid effects admitted in the fixture |
|---|---:|
| Initial precheck | 5 |
| Version recheck | 1 |
| Full-state and epoch recheck | 0 |

All preserve the unchanged positive. A database uniqueness constraint refuses the duplicate control. The full-state epoch predicate addresses the selected stale and ABA cases because the fixture assumes a trustworthy writer advances the epoch for every relevant change. This is a controlled local interleaving, not a simultaneous distributed concurrency or adversarial storage test.

Consider an illustrative release authorization issued under generation seven. Before admission, the owner revokes it at generation eight and later re-enables the same policy text at generation nine. A receipt bound to generation seven is not automatically current merely because its policy bytes match generation nine. The applicable authority and current decision need to be established.

### Preserve the audit boundary

The audit atomicity experiment runs four actual SQLite controls twice. In the split-transaction failure case, the effect persists while the audit write fails its constraint. In the combined transaction, the corresponding failure rolls the entire local transaction back. Both positive controls commit.

That is useful evidence for local transactional coupling, not a general requirement that every external effect and audit share a database. A real deployment, remote write or message can occur outside the coordinator's transaction. An external effect may succeed while acknowledgement is lost. The appropriate design must preserve durable intent, observe the actual outcome, distinguish an unknown effect from a refusal, and support legitimate reconciliation. Do not report fictitious rollback simply because local recording failed.

The [OASIS XACML core](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html) and [administration/delegation public-review draft (2014)](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-administration-v1-spec-en.html) illustrate explicit policy composition and delegation contracts. [NIST SP 800-205](https://www.nist.gov/publications/attribute-considerations-access-control-systems) distinguishes attribute authority and lifecycle considerations. The [Zanzibar paper](https://www.usenix.org/conference/atc19/presentation/pang) describes causal ordering and external consistency in a deployed authorization system. These are relevant design references, not evidence that their exact architectures, policy algorithms or performance transfer to repository delivery.

### Examine actual invocation coverage

Consider three function classes: mediated effects, read-only observation and local verification. Mediation relies on a trusted host and cannot enforce a bypassing host; observation does not prevent protected effects; local verification does not establish external qualification, actual protection or billing. Assess the actual invocation boundary rather than infer enforcement from a declaration.

These are useful bounded capabilities. An advisory system is not defective for being advisory if that is its contract. The problem arises when a downstream consumer treats its output as an authority or enforcement guarantee that it does not provide.

## 7. Additional review must contribute additional value

Review can detect a defect, improve an architecture, guide repair, transfer knowledge and develop shared understanding. Counting comments or approvals alone measures none of those outcomes reliably.

The [McIntosh review study](https://rebels.cs.uwaterloo.ca/journalpaper/2015/03/03/an-empirical-study-of-the-impact-of-modern-code-review-practices-on-software-quality.html) reports associations between review coverage, participation, expertise and post-release defects. [Bacchelli and Bird](https://doi.org/10.1109/ICSE.2013.6606617) and [Google's modern review case study](https://research.google/pubs/modern-code-review-a-case-study-at-google/) motivate outcomes beyond defect detection. Their designs do not establish a universal causal benefit from adding a mandatory reviewer.

[DORA's change approval guidance](https://dora.dev/capabilities/streamlining-change-approval/) reports a negative association between external approval and delivery performance and no evidence of lower failure rates in its cited survey analysis. This supports investigating approval friction, not removing an applicable independent or external requirement. A survey association cannot supersede governing authority.

The [2026 enterprise preprint](https://arxiv.org/abs/2607.01904) reports 802 developers and 196,212 PRs from January 2024 through April 2026, with the stated doubling target eventually reached in the tenth month (abstract, version 4). The panel count is not the estimation-sample count: Appendix A, Table V reports 564 developers for that analysis. The abstract describes a changing adoption trajectory; the exact throughput multiplier and reviewer-load comparison are not reproduced here. Stable merge and revert rates do not establish semantic quality. This is a single-company observational study with a changing workload and tools, not a randomized estimate of reviewer benefit.

Automation bias can also increase reliance on an assessment without improving verification. The [Lyell and Coiera systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7651899/) covers 40 studies in human factors and healthcare. Its quality assessment reports a median sample size of 30; its discussion describes mostly limited or null effects of the investigated mitigation interventions, with contextual reliability information helpful in some conditions. Direct full-text appraisal remains incomplete. It supports challenging verification difficulty and reliance, not importing a healthcare error rate into software engineering.

### Model the review queue and the repair path

The initial review saturation experiment compares three optional second-review strategies against one mandatory substantive review, using paired constructed workloads. Across 864 trajectories and 648 contrasts, fewer escaped defects can coexist with more escaped-plus-pending defects. More approvals can coexist with fewer healthy admissions.

The model initially lacks repair and false-positive reconciliation, and its monotone flags constrain throughput. The subsequent review and repair model adds separate repair and review queues, a bounded repair attempt with stipulated 80% success, perfect false-positive triage, re-review and possible guidance savings. It produces 768 trajectories and 576 contrasts.

| Optional second review vs baseline | Healthy delivery improves / worsens / ties | Four-endpoint improvement without worsening others | More unresolved defects |
|---|---:|---:|---:|
| Blind (`blind`) | 42 / 148 / 2 | 25 | 92 |
| Coupled (`coupled`) | 0 / 153 / 39 | 0 | 114 |
| Targeted (`targeted`) | 88 / 88 / 16 | 41 | 40 |

The names match the implemented modes: blind reviews every item a second time using a separate modeled detection draw without reliance; coupled reviews every item again using the first detection draw for defective items and the stipulated reliance parameter (its false-positive draw is separate); targeted invokes the blind-style second review only for tagged items. These are assumptions about detector behavior, not proof of independent human reviewers or principals. The targeted policy has favorable and adverse cases. Blind also improves healthy delivery in some conditions, but consumes finite capacity. Coupled has no healthy-delivery improvements in this workload family; this is not proof that every correlated review is worthless.

These are constructed comparisons, not actual human error or productivity measurements. The repair assumptions and detector profiles are deliberately supplied by the model. The mandatory baseline is never removed.

The reader should measure detection, false findings, independence, repair guidance, re-review, attention, queue residence, healthy admitted scope and knowledge transfer separately. A second review that materially reduces repair work can justify its burden. A second signature that contributes no new applicable evidence and delays urgent work may be unnecessary, subject to the actual authority.

### Challenge the target metric

The five proxy-target controls distinguish actual improvement, rubber stamping, holding everything to achieve zero escapes, inflating test counts and omitting a required mechanism. These are constructed examples, not observations of anyone's intent to manipulate a metric.

A governance dashboard reporting zero escaped defects after admitting no work has not established better product delivery. A reviewer producing more comments has not necessarily improved the design. A procedure that maximizes approval counts without establishing independent judgment may be optimizing the wrong variable. Preserve offered demand, valid positive outcomes and the actual intended property.

## 8. Measure governance mechanisms against the actual incumbent

The incremental governance comparison follows Chapter 8. Among eligible mechanisms with the same required outcome, let C denote total lifecycle cost and L the appropriately measured or scenario-defined residual consequence loss. Relative to the incumbent, the incremental value of alternative 2 is:

$$
\Delta V=(L_1-L_2)-(C_2-C_1).
$$

C includes construction, execution, human and agent effort, maintenance, false-hold delay, transition and recovery. Count only once the economic events already attributed to those activities. Keep unmeasured consequences and calibration unknown. No favorable monetary result authorizes violation of a mandatory property.

Consider existing native rules, written policy, manual decisions, advice, host mediation, evidence-bound admission and independent review. More than one may contribute. The simplest valid alternative may be a narrow native rule and explicit owner decision; a more extensive policy evaluator may be justified by scope or input validation. Neither is universally sufficient.

### Constructed comparison of a broad and narrow predicate

In a constructed comparison, a narrower predicate agrees with the incumbent on well-formed inputs but accepts malformed inputs that the incumbent refuses. Even if the narrower predicate is faster, the differing input-validation contract prevents an equal-assurance cost comparison.

Fair substitution requires independently guaranteed input validity and equivalent applicable decision support. Neither predicate authenticates declarations or authorizes cutover. A hold may mean no demonstrated incremental benefit rather than a failed technical qualification.

### Structural overlap is not verified authority

A structural overlap check can accept a logically consistent declaration about independence or retirement without verifying the declaration’s truth. Construct an adverse control in which a false claim is paired with a syntactically valid receipt. A pass at the structural boundary establishes neither actual optimization nor authorized effect.

A richer graph check and a narrow lookup have different prerequisites. A narrower lookup may suffice for a separately verified fixed graph. Compare applicable assurance and lifecycle cost before choosing. Chapter 10 illustrates this assessment method.

## 9. Transfer governance principles, not universal procedures

Different products require different legitimate authority and evidence.

| Decision class | Example consequential decision | Authority or evidence to establish |
|---|---|---|
| Exposed behavior | Expose a new behavior to customers | Environment approval, data obligations and verified live journey |
| Distributed artifact | Publish a compatible artifact | Maintainer and registry authority, installed consumer and provenance |
| Installed operation | Enable host-side operation | Actual installed native behavior, host permissions and applicable release policy |
| Generated output | Accept a generated result or artifact | Specification, semantic oracle and evidence consumer |
| Protected operation | Enforce a protected operation | Actual invocation coverage, applicable permission and independent oversight |
| Data-dependent decision | Use a model or dataset in a target context | Lineage, relevant evaluation, rights and access |
| Safety-sensitive operation | Operate on a physical target | Actual applicable hardware, hazard and program-specific assurance |

The [NASA-STD-8739.8B catalog](https://standards.nasa.gov/standard/nasa/nasa-std-87398) scopes systematic software assurance, safety and independent verification and validation for software developed by or for NASA through retirement. The [FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software) issued in February 2026 concerns medical-device production and quality-management-system software and supersedes the earlier guidance identified in the research. Neither establishes a general open-source obligation or an exemption from actual applicable validation. [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) supplies recommendations, not automatically binding law.

These are retained source appraisals. They are not a new legal determination of applicability. Verify actual law, contract, program requirements and authorized policy before applying a specific rule. The fact that a mechanism appears expensive or inconvenient does not make it discretionary.

## 10. Apply the method: investigate a governance procedure

Choose one procedure and one decision that consumes its result. For instance, investigate a repeated approval requirement that appears to add delay without improving qualification.

1. **Identify the real obligation.** Recover the applicable authority, exact scope, version, intended property, decision owner and mandated mechanism if any. Classify mixed and unknown requirements explicitly.
2. **Observe the actual incumbent.** Determine whether it executes, which subject it observes, which oracle it uses, what evidence it reports, and whether the actual effect path consumes that evidence.
3. **Reproduce the meaningful failure or burden.** Include positive, adverse, stale, invalid, duplicate, authorized-exception and recovery cases as relevant. A failed assumption about the incumbent may justify no change.
4. **Compare the smallest eligible alternatives.** Preserve the technical properties, binding procedures and required independence. A focused native control, a manual decision or a clearer typed result may suffice.
5. **Measure contribution and cost.** Observe qualified scope, actual false admissions and holds, repair, knowledge transfer, delay, operating effort, transition and recovery. Distinguish modeled and observed values.
6. **Submit the decision to the authorized owner.** A research recommendation is not permission to change protection, credentials, governance or the release mechanism. Establish native acceptance and independent evidence where required.

The procedure should be no more elaborate than necessary to establish the decision. Do not make writing a six-part assessment a universal obligation. For a small defect, a scoped reproduction and authorized correction may provide all required evidence. For a consequential effect boundary or binding independent review, greater rigor may be necessary.

## 11. Test your reasoning

**Exercise 1. Classify the obligation.** An undocumented atomicity invariant must hold. A current owner rule mandates two independent release reviewers. A preferred report template is replaceable. Classify each and explain what may be changed without superseding authority.

**Exercise 2. Investigate a required-check mismatch.** In a constructed scenario, a successful run reports a check identity that differs from the identity specified by a retrieved policy. A later admission is observed. What is established, what is not, and what should you retrieve before recommending a correction?

**Exercise 3. Distinguish absence from invalidity.** An auditor returns zero findings for malformed input and a valid empty configuration. Explain the missing result distinction and design a positive and an adverse control for a corrected interface.

**Exercise 4. Challenge an exception.** An authenticated exception waives a report-format approval, but the actual required product oracle fails. May the release proceed? What additional constraints apply even to a properly scoped procedural waiver?

**Exercise 5. Handle ABA.** A permission is revoked and later restored with identical policy bytes. An earlier receipt still exists. Explain why value comparison may fail and when a generation check is sufficient in the local fixture.

**Exercise 6. Preserve actual effect custody.** A remote operation may have succeeded before an audit write failed. Can the coordinator report a rollback? Distinguish local transaction guarantees from external reconciliation.

**Exercise 7. Evaluate additional review.** In the repair model the targeted second review improves healthy delivery in 88 of 192 contrasts and worsens it in 88. Explain why the result does not justify either universally requiring or removing that reviewer. What should a real comparison measure?

**Exercise 8. Compare mechanisms fairly.** In a constructed example a narrow predicate is ten times faster than an incumbent and agrees on twelve well-formed decisions, but accepts three malformed inputs that the incumbent refuses. Is it an equivalent economic comparator? Under what separately established conditions might it be eligible? These values are instructional assumptions, not historical measurements.

**Exercise 9. Interpret structural PASS.** An overlap assessment passes under declared independence and retirement evidence, but explicitly reports host authentication false. Which conclusions are supported? What is required before retiring the actual check?

**Exercise 10. Evaluate a governance simplification.** Construct a read-only investigation of a required procedure that appears unnecessary. Include legitimate authority, actual mechanism coverage, evidence and cost comparison, independent review where required and the authorized disposition. State a result that would justify retaining the incumbent.

[Worked solutions and feedback](../practice/09-governance-solutions.md)

## Engineering takeaway

Good governance establishes legitimate authority and applicable evidence at the boundary that matters. Its quality is not measured by procedural volume or rigidity. Preserve technical invariants, binding obligations and legitimate independence; challenge false admissions and unnecessary holds; distinguish observations, decisions, effects and outcomes. Simplify only where the authorized alternative demonstrably preserves what matters.

Chapter 10 illustrates how to apply the same reasoning to a control under evaluation. The method must withstand the same evidence and economic requirements imposed on the systems it investigates.

[Chapter 10: Evaluating an engineering control: a methods illustration](10-engineering-control-evaluation.md) · [Chapter 8](08-lifecycle-portfolio-economics.md) · [Contents](../README.md)

## Evidence and further study

Original protocols, historical records and source identities remain in restricted custody.

The original research has bounded author-side methodological sufficiency, not independent empirical acceptance. Complete actual authority and check-source history, native effect coverage and recovery, user outcomes, independently controlled oracles, representative reviewer/repair workload and matched lifecycle costs remain open. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 9](../practice/harbor-dispatch-case.md#9-governance-separate-evidence-from-permission) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#9-governance). [Laboratory 5](../practice/labs/governance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
