# Chapter 9: Procedural Efficacy and Governance
*Public working manuscript, evidence-restored edition. Rights reserved pending clearance; final publication and independent acceptance remain pending.*

**What you will learn:** classify technical and procedural obligations without inventing authority; distinguish an observation, a qualification verdict, a decision and an enforced effect; evaluate exceptions and policy changes; assess the marginal contribution of review; and simplify governance without discarding necessary safeguards.

Chapter 8 established that economic comparisons begin with eligible alternatives. This chapter explains what makes an alternative eligible and how to investigate whether the governing procedure actually contributes to its intended outcome. It develops the retained Chapter 09 research rather than establish a new binding policy.

## 1. A successful check that did not answer the required question

In November 2026, the Case M [case record] investigation reported a merge obstruction involving required check names. The research later retrieved two active rulesets. One required unprefixed acceptance contexts for Ubuntu and ARM; the other required contexts with a bootstrap prefix. The historical [case record] recorded two successful jobs using the unprefixed names.

This is direct evidence of a difference between the returned rule contexts and the historical successful job names. It is not a complete reconstruction of the effective merge-time configuration. The two rulesets have different bypass actors, and current configuration does not establish which conditions governed the earlier decision.

The investigation also recovered a subsequent Case M record merge. That corrects the interpretation that the reported block permanently prevented delivery. The actual resolution path, applicable historical rule composition and any authorized exception remain unknown. Neither an unauthorized bypass nor a permanent obstruction was demonstrated.

The distinction matters because a technical correction and a governance correction may solve different problems. If the jobs establish the intended native acceptance properties but the required context names are wrong, repairing the mapping may be appropriate. If an apparently redundant context establishes a distinct required proposition, deleting it can weaken admission. Before choosing either action, determine what the rule requires, why it exists and who can legitimately change it.

The historical evidence ledger retains the ruleset identities, job records, dates and limits. The question for the rest of this chapter is how to connect a procedure's legitimate authority to its actual engineering contribution.

## 2. Classify the obligation before choosing the mechanism

An obligation is a property or condition that must be established for a defined outcome. A mechanism is how a system observes, establishes or enforces that property. They are not interchangeable.

The original casebook distinguishes five classifications. More than one can apply to a single requirement.

| Classification | Question | Example |
|---|---|---|
| Technical necessity | Would the required invariant or outcome fail without it? | An all-or-nothing update for a durable transaction |
| Binding procedural necessity | Does applicable current authority require the condition or a particular mechanism? | Two qualified release approvers under an applicable rule |
| Platform or environment constraint | Does the actual execution or admission environment impose it? | A native ABI or required provider context |
| Discretionary convention | Can the authorized owner replace it without losing a required property? | A preferred report format |
| Unknown or mixed | Is authority, scope, interpretation or applicability incomplete or conflicting? | An inaccessible policy endpoint or expired delegation |

Consider three illustrative cases from that casebook.

First, an application must not record a successful transfer while losing the corresponding durable state. Even if no policy document mentions atomicity, the invariant remains technically necessary. The implementation need not use a particular database transaction if another adequate mechanism can establish the invariant.

Second, a legitimate owner requires two qualified people to approve a release. A single reviewer may be able to detect the same technical defect. That does not authorize replacing the required two-person procedure. The particular decision requirement remains binding until it is legitimately superseded.

Third, a report uses a particular prose template merely by preference. The owner confirms it can be replaced and no required evidence field depends on its formatting. A simpler report can be a valid comparator.

The third case is not a model for the second. Unknown authority is not evidence of discretion. A valid waiver of a formatting approval does not create a missing technical result. A technical result does not confer permission to mutate protected state.

For a consequential obligation, recover its intended property, source of authority, version and effective time, scope, subject, consumer and consequence of omission. Establish whether the authority requires a particular mechanism or allows alternatives. The twelve casebook scenarios are stipulated teaching cases, not a measured classification accuracy or interrater study.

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

The Chapter 09 Case G snapshot illustrates the limit. The returned ruleset [source identity withheld] required PRs and reported ordinary approval count zero, with no returned status-check rule. Classic protection returned HTTP 403, and effective-rule retrieval failed. Meanwhile, the pinned governance document required applicable independent judgment, exact-revision evidence and accountable decision authority.

A configuration inventory and a written rule are distinct kinds of evidence. The incomplete provider response does not prove unprotected main, nor does the governance text prove every transition enforced its requirements.

The five historical PR rosters include four merged PRs, one open draft at the recorded checkpoint and five returned review submissions. All five are COMMENTED, four refer to nonfinal revisions, and none is APPROVED. These records cannot demonstrate an actual stale APPROVED acceptance. An authorized decision could also be recorded outside the returned review roster. Recover the relevant decision evidence before making an allegation.

This is precisely the discipline required when auditing a control system: a missing record may justify further investigation or a hold, not an invented conclusion.

## 4. Distinguish valid-empty from invalid or unavailable

A particularly useful source example comes from the historical Case I MCP configuration auditor. The research recovered the pinned auditor, corrected an initial source-reconstruction whitespace discrepancy and executed the exact auditor source in a local harness.

Nine fixtures ran twice. Three invalid-input cases (malformed JSON, wrong root shape and wrong server shape) returned zero findings. Two valid-empty cases also returned zero findings. Four positive-risk fixtures preserved the intended detection and synthetic path/secret redaction. A repeated permission name was counted twice when present in separate fields.

| Observation | Legitimate interpretation |
|---|---|
| Valid supported configuration, no findings | No risks identified by this detector in the supplied scope |
| Invalid or unsupported input | No valid assessment established |
| Unavailable input | Assessment cannot be completed from the supplied source |
| Valid input with findings | Investigate the specific detected conditions |

The historical implementation did not expose all those states distinctly. The source composition audit additionally finds that the scan command increments the scanned count before parsing. Its health mapper can report contract-verified status based on a positive scan count and absence of a storage failure, without a parse-success input.

The parser ambiguity is an actual local replay result. The combined native command and health behavior is a source-derived possibility, not an executed installed-host finding. The auditor is not an enforcement gate. The favorable controls also matter: a useful risk detector should not be discarded because its result contract needs refinement.

A candidate correction would preserve the risk findings while representing invalid, unavailable, valid-empty and findings-bearing results separately. That is a hypothesis for a subsequent implementation investigation, not a change made by this research. See the raw replay.

This distinction also applies to execution records. An empty returned job roster can be a valid observation of the provider response while remaining insufficient evidence that a mandatory detector ran or that actual cost was zero. A negative timestamp interval in an otherwise successful attempt prevents complete timing accounting without, by itself, invalidating the provider's reported semantic conclusion. See the public adverse-history receipts and retry-history study. Keep data validity, proposition validity and admission authority separate.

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

The [OASIS XACML core](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html) and [administration/delegation profile](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-administration-v1-spec-en.html) illustrate explicit policy composition and delegation contracts. [NIST SP 800-205](https://www.nist.gov/publications/attribute-considerations-access-control-systems) distinguishes attribute authority and lifecycle considerations. The [Zanzibar paper](https://www.usenix.org/conference/atc19/presentation/pang) describes causal ordering and external consistency in a deployed authorization system. These are relevant design references, not evidence that their exact architectures, policy algorithms or performance transfer to repository delivery.

### Examine actual invocation coverage

The historical source audit identifies complementary boundaries across the portfolio:

- Case G operation dispatch implements an opt-in mediated host contract, reobserves and consumes attempt identity before dispatch, and reports uncertainty. It relies on trusted host lease and custody. It does not enforce a bypassing or dishonest host, and its report does not claim verified execution authorization or persistence.
- Case J source bindings distinguish source revision, unauthorized, stale and contradictory observations. Read-only source observation is not protected effect prevention.
- Case L local FinOps preflight refuses hosted Actions execution, checks source identity and reports local-only results with external qualification, protection and billing claims explicitly absent.

These are useful bounded capabilities. An advisory system is not defective for being advisory if that is its contract. The problem arises when a downstream consumer treats its output as an authority or enforcement guarantee that it does not provide.

## 7. Additional review must contribute additional value

Review can detect a defect, improve an architecture, guide repair, transfer knowledge and develop shared understanding. Counting comments or approvals alone measures none of those outcomes reliably.

The [McIntosh review study](https://rebels.cs.uwaterloo.ca/journalpaper/2015/03/03/an-empirical-study-of-the-impact-of-modern-code-review-practices-on-software-quality.html) reports associations between review coverage, participation, expertise and post-release defects. [Bacchelli and Bird](https://doi.org/10.1109/ICSE.2013.6606617) and [Google's modern review case study](https://research.google/pubs/modern-code-review-a-case-study-at-google/) motivate outcomes beyond defect detection. Their designs do not establish a universal causal benefit from adding a mandatory reviewer.

[DORA's change approval guidance](https://dora.dev/capabilities/streamlining-change-approval/) reports a negative association between external approval and delivery performance and no evidence of lower failure rates in its cited survey analysis. This supports investigating approval friction, not removing an applicable independent or external requirement. A survey association cannot supersede governing authority.

The [2026 enterprise preprint](https://arxiv.org/abs/2607.01904) reports 802 developers and 196,212 PRs from January 2024 through April 2026, with eventual 2.09-times per-capita throughput and roughly doubled reviewer load. Flat revert rates and a slightly declining merge rate (91% to 85%) do not establish semantic quality. This is a single-company observational study with a changing workload and tools, not a randomized estimate of reviewer benefit.

Automation bias can also increase reliance on an assessment without improving verification. The [Lyell and Coiera systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7651899/) covers 40 studies and 17 experimental tasks in human factors and healthcare. Its quality assessment reports a median sample size of 30; its discussion describes mostly limited or null effects of the investigated mitigation interventions, with contextual reliability information helpful in some conditions. The authors did not pool results in a meta-analysis. It supports challenging verification difficulty and reliance, not importing a healthcare error rate into software engineering.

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

The mechanism matrix identifies existing native rules, written policy, manual decisions, advice, host mediation, evidence-bound admission and independent review. More than one may contribute. The simplest valid alternative may be a narrow native rule and explicit owner decision; a more extensive policy evaluator may be justified by scope or input validation. Neither is universally sufficient.

### Actual strategy evaluator versus a narrower predicate

The research executes the pinned advisory control strategy evaluator transferred from Case F v1.6.2 and compares it with a narrower fixed-shape predicate. Eighteen well-formed fixture decisions agree. Five malformed inputs are refused by the actual evaluator and accepted by the narrow comparator. Four runs supply 48 paired timing samples.

| Local comparison run | Narrow median speed advantage |
|---|---:|
| 1 | approximately 24.3 times |
| 2 | approximately 25.1 times |
| 3 | approximately 23.6 times |
| 4 | approximately 21.2 times |

The narrow predicate is faster on these inputs, but does not establish the same validation or diagnostic output. A fair substitution would require separately guaranteed input validity and equivalent applicable decision support. Neither evaluator authenticates the declared evidence or authorizes cutover. The actual evaluator leaves an unresolvable proof reference and a high-maintenance example unqualified candidates for validation. An unchanged-incumbent HOLD can mean no projected improvement rather than a failed technical gate.

The initial comparison and readback establish a local mechanism comparison, not a lifecycle savings estimate. This is the same principle as the previous chapter's measured reuse overhead: compare the work that each alternative actually performs.

### Structural overlap is not verified authority

The actual overlap and host CLI replay executes pinned source for 17 controls twice. Thirteen are refused. A positive baseline and three adverse declaration-bound cases receive structural PASS. The latter supply claims of independence, retirement and a false condition accompanied by success receipts.

The cutover reports explicitly mark host authentication false, optimization completion false and observed savings unknown. A structural analysis can establish that a supplied graph is internally consistent under its definitions; it cannot authenticate a claim of independent evidence or actual retired execution. No native consumer misuse was established.

The reference mechanism adds graph expansion, validation and diagnostics beyond a direct receipt lookup. For a fixed, independently verified graph a narrower lookup may suffice, but the research does not establish equal assurance or comparative native lifecycle cost. This becomes an important question in Chapter 10, where the book subjects advisory control itself to investigation.

## 9. Transfer governance principles, not universal procedures

Different products require different legitimate authority and evidence.

| Product archetype | Example consequential decision | Authority or evidence to establish |
|---|---|---|
| SaaS | Expose a new behavior to customers | Environment approval, data obligations and verified live journey |
| OSS library or SDK | Publish a compatible artifact | Maintainer and registry authority, installed consumer and provenance |
| Desktop application | Enable host-side operation | Actual installed native behavior, host permissions and applicable release policy |
| Compiler or proof tool | Accept a generated proof or artifact | Specification, semantic oracle and evidence consumer |
| Security tooling | Enforce a protected operation | Actual invocation coverage, applicable permission and independent oversight |
| AI or data system | Use a model or dataset in a target context | Lineage, relevant evaluation, rights and access |
| Embedded or safety-critical system | Operate on a physical target | Actual applicable hardware, hazard and program-specific assurance |

The [NASA-STD-8739.8B catalog](https://standards.nasa.gov/standard/nasa/nasa-std-87398) scopes systematic software assurance, safety and independent verification and validation for software developed by or for NASA through retirement. The [FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software) appraised in February 2026 concerns medical-device production and quality-management-system software and supersedes the earlier guidance identified in the research. Neither establishes a general open-source obligation or an exemption from actual applicable validation. [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) supplies recommendations, not automatically binding law.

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

**Exercise 2. Investigate a required-check mismatch.** A historical successful run emits unprefixed contexts while a returned ruleset requires prefixed contexts. The PR later merges. What is established, what is not, and what should you retrieve before recommending a correction?

**Exercise 3. Distinguish absence from invalidity.** An auditor returns zero findings for malformed input and a valid empty configuration. Explain the missing result distinction and design a positive and an adverse control for a corrected interface.

**Exercise 4. Challenge an exception.** An authenticated exception waives a report-format approval, but the actual required product oracle fails. May the release proceed? What additional constraints apply even to a properly scoped procedural waiver?

**Exercise 5. Handle ABA.** A permission is revoked and later restored with identical policy bytes. An earlier receipt still exists. Explain why value comparison may fail and when a generation check is sufficient in the local fixture.

**Exercise 6. Preserve actual effect custody.** A remote operation may have succeeded before an audit write failed. Can the coordinator report a rollback? Distinguish local transaction guarantees from external reconciliation.

**Exercise 7. Evaluate additional review.** In the repair model the targeted second review improves healthy delivery in 88 of 192 contrasts and worsens it in 88. Explain why the result does not justify either universally requiring or removing that reviewer. What should a real comparison measure?

**Exercise 8. Compare mechanisms fairly.** A narrow predicate is twenty times faster and matches 18 normal fixture decisions, but accepts five malformed inputs refused by the incumbent. Is it an equivalent economic comparator? Under what separately established conditions might it be eligible?

**Exercise 9. Interpret structural PASS.** An overlap assessment passes under declared independence and retirement evidence, but explicitly reports host authentication false. Which conclusions are supported? What is required before retiring the actual check?

**Exercise 10. Evaluate a governance simplification.** Construct a read-only investigation of a required procedure that appears unnecessary. Include legitimate authority, actual mechanism coverage, evidence and cost comparison, independent review where required and the authorized disposition. State a result that would justify retaining the incumbent.

[Worked solutions and feedback](../practice/09-governance-solutions.md)

## Engineering takeaway

Good governance establishes legitimate authority and applicable evidence at the boundary that matters. Its quality is not measured by procedural volume or rigidity. Preserve technical invariants, binding obligations and legitimate independence; challenge false admissions and unnecessary holds; distinguish observations, decisions, effects and outcomes. Simplify only where the authorized alternative demonstrably preserves what matters.

Chapter 10 applies the same reasoning to advisory control itself. The methodology must withstand the same evidence and economic requirements imposed on the systems it investigates.

[Chapter 10: Evaluating an engineering control: advisory control as an author-side case study](10-engineering-control-evaluation.md) · Full research · [Chapter 8](08-lifecycle-portfolio-economics.md) · [Contents](../README.md)

## Evidence and further study

Full research Chapter 09 v0.6 · Formal model · Obligation casebook · Historical ledger · Mechanism matrix · Claim register · Bibliography · Closure crosswalk · Author closure · Independent handoff.

The original research has bounded author-side methodological sufficiency, not independent empirical acceptance. Complete actual authority and check-source history, native effect coverage and recovery, user outcomes, independently controlled oracles, representative reviewer/repair workload and matched lifecycle costs remain open. Actual reader comprehension remains unestablished.

## Continue the practical thread

Apply [Harbor Dispatch decision 9](../practice/harbor-dispatch-case.md#9-governance-separate-evidence-from-permission) before reading its [worked decision](../practice/harbor-dispatch-solutions.md#9-governance). [Laboratory 5](../practice/labs/governance.md) investigates a related mechanism in a separate constructed fixture; it is not a continuation of the original empirical population.
