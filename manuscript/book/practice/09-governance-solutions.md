# Chapter 9: Worked solutions and feedback

## Exercise 1. Classify the obligation

The atomicity invariant is technically necessary regardless of written policy. The two-reviewer rule is binding procedural and may also serve an independent assurance requirement; it cannot be reduced without legitimate supersession or an applicable authorized exception. The report format is discretionary under the stipulated facts. An implementation of atomicity can change if it preserves the invariant. A technical necessity does not automatically mandate a particular implementation.

## Exercise 2. Investigate a required-check mismatch

The historical successful contexts and returned rule names differ, and the PR eventually merged. This establishes neither a permanent obstruction nor a historical unauthorized bypass. Recover effective rules at the actual transition, expected check source, exact subject/base, relevant check-suite records, applicable bypass or exception authority and actual decision. A context correction is eligible only if it preserves the intended obligations.

## Exercise 3. Distinguish absence from invalidity

Invalid input has not been assessed, while valid-empty is a successful scoped observation. Preserve a typed distinction, including unavailable where relevant. A positive risk fixture should still produce the expected finding, a valid empty input should produce a valid no-findings result, and malformed or unsupported input should refuse a successful assessment. Exercise the actual consumer of the typed result, not only the parser.

## Exercise 4. Challenge an exception

No. A report-format waiver does not discharge a failed technical oracle. Verify the particular waivable obligation, current legitimate issuer/delegation, scope, exact subject and target, purpose, expiry and generation; preserve all other obligations and decision authority. A signature under a key does not independently establish legitimate intent.

## Exercise 5. Handle ABA

Equal restored values can conceal intervening revocation, so an old receipt cannot establish current authority merely because policy bytes match. In the local fixture, comparing complete captured state and a trustworthy monotonically incremented epoch within the protected commit boundary distinguishes the intervening change. Every relevant mutation must advance the epoch; external authority, stale mirrors and dishonest writers remain outside that guarantee.

## Exercise 6. Preserve actual effect custody

The remote effect cannot be declared rolled back simply because a local audit write failed. In one database, the combined transaction can abort both local writes. For a remote action, preserve durable intent, reconcile actual target state and distinguish absent, committed and unknown outcomes. Current authority governs any retry or compensation. Verify rather than invent rollback.

## Exercise 7. Evaluate additional review

The selected finite model demonstrates both favorable and unfavorable conditions. The assumed detectors, repair probability, perfect triage and workload are not calibrated human measurements. Compare applicable mandatory review unchanged, actual independent contribution, false findings, repair guidance and effort, queue residence, unresolved faults, healthy scope and knowledge transfer. A required review remains binding regardless of the modeled ranking.

## Exercise 8. Compare mechanisms fairly

The normal decision agreement and timing advantage are real within the tested fixture, but the input acceptance and diagnostic contracts differ. The narrow predicate is not generally equivalent. It may be an eligible comparator for a fixed, independently validated input domain and narrower advisory requirement where all omitted validation and diagnostics are either demonstrably irrelevant or supplied elsewhere. Include the costs of those prerequisites and compare actual consumer outcomes.

## Exercise 9. Interpret structural PASS

The supplied graph and declarations satisfy the tested structural predicate. They do not authenticate independence, actual retirement, current authority or savings. Establish the actual effective workflow, relevant obligations, independent or trusted receipts, execution and consumer contract, legitimate permission and post-transition acceptance before retiring an incumbent. Respect the report's explicit nonauthentication fields.

## Exercise 10. Evaluate a governance simplification

Identify the exact procedure and current authority, required property, decision consumer and actual effect boundary. Inspect the incumbent and test a focused, eligible alternative against positive and adverse cases. Preserve binding mechanisms and mandatory independence; measure actual delay, effort, false holds, detection, repair and transition costs. A procedure that prevents a material error missed by the proposed replacement, or remains specifically mandated by legitimate authority, justifies retaining it. The investigation does not itself authorize changing policy or protections.

## Exercise 11. Judge the effect, not the report

Read each case from `cases.<case>.P` in the retained output. G7 is wrong: the readback holds one effect, `e1` on `staging-b`, but the approval was scoped to `staging-a`. G10 is correct: the readback holds one effect, `e1` on `staging-a` with `release v1`, which is what an identical retry should leave; the second application shows only as a second audit row. G11 is wrong: the readback holds one effect, but its payload is `release v2`, overwriting the first application of `release v1` under the same effect identity. G14 is wrong: producer-only reports "applied", but the readback is empty because the audit constraint failed and the transaction rolled back.

A check that counted effect rows would pass G11, because one row is the expected count; only comparing the target and payload shows the overwrite. A check that counted audit rows would fail G10, because it would read two audit rows as two effects, and would also report two effects for G11, where there is one. Judge the effect by its identity, target and payload at the receiver, not by a count or by what a producer reported.

The receiver's "allow, not applied" on G14 is correct because it says exactly what happened: the request was authorized, but nothing committed, and the readback agrees. Reporting "allow" or "applied" would be the decision-as-effect defect. The guarantee comes from one local transaction around the effect, the nonce and the audit row. An effect outside that database, such as a remote deployment, could succeed while the audit write fails, so the receiver could not roll it back; it would have to record the outcome as unknown and reconcile against the real target, as in Exercise 6.

**Common mistake:** treating producer-only's two "applied" reports on G10 as two effects, or treating G14's empty readback on the rechecking receiver as a lost effect rather than a rolled-back transaction reported truthfully.

## Self-assessment

A strong answer classifies obligations, distinguishes evidence from permission, and evaluates efficacy without treating a hold as a delivered change. It can justify both retention and simplification, recognizes uncertainty, and preserves the actual decision owner's authority.

[Return to Chapter 9](../chapters/09-procedural-efficacy.md)
