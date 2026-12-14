# Chapter 6: Worked solutions and feedback

## Exercise 1. Separate the propositions

Verified identity establishes the specified byte identity under custody assumptions. A valid signature establishes the signed message's integrity and key possession under a trusted verification contract, not every claimed behavior. The timezone-sensitive target requirement fails. Verify actual target configuration and the relevant behavioral oracle; preserve other required provenance and authority conditions. Identical bytes are not identical behavior across all environments.

## Exercise 2. Challenge equivalence

No. The endpoint difference is 1.5, greater than the tolerance of one. Pairwise closeness need not be transitive. Each transfer must establish the required directional implication with compatible intermediate assumptions; an accumulation of approximate matches may fail at the intended endpoint.

## Exercise 3. Evaluate a clean checkout

The normalized-text verdict may transfer for the specified normalized proposition if the exact subjects, applicable workload, oracle, trust and authority remain justified. It does not establish raw byte identity. A byte-sensitive consumer needs evidence of the actual consumed bytes and its required behavior. A clean Git tree is not proof of identical checkout transformations.

## Exercise 4. Diagnose installed behavior

Archive and installation integrity are distinct from the intended CLI behavior. Execute the actual installed CLI against an independently justified expected result, verifying resolution to the installed package rather than the source checkout. A constructed wrong-result package that exits zero is an adverse control; a correct package producing the intended value is a positive control. Include absent resources where applicable. Do not reject all structurally valid packages merely because a structural check cannot establish behavior.

## Exercise 5. Interpret resource enforcement

The limit operated: only 1,024 bytes were written. The false successful exit is a reporting/completion failure. Observe actual byte count, required content and semantic result as well as process status. The original follow-up shows that explicit close propagates failure in the selected fixture, but does not prove every program or storage system behaves that way.

## Exercise 6. Assess trust and revocation

A valid signature under a key does not establish independent administration, truth of the message or current permission. Verify the trusted producer, expected subject and statement, and current trust/authority. A revocation between preflight and effect can invalidate the earlier permission. Require a justified destination authority boundary or safe hold; a local serialized transaction is not a universal distributed solution.

## Exercise 7. Compare historical placement

87/9,099 × 100 ≈ 0.956%. It bounds gross removed historical occupied intervals for these two named jobs alone, conditional on eligible authorized relocation. Establish the exact obligations, actual candidate/context, alternative evidence, unchanged necessary complementary jobs and actual costs including local execution, transfer and verification. It is neither a bill nor a maximum across every potentially portable obligation.

## Exercise 8. Choose complementary evidence

A deterministic closed-input source property may be portable after establishing the projection, actual subject, detector, trust and authority. Mock authentication does not establish live service identity or binding. A checkout test does not establish actual installed CLI or package behavior. Require relevant installation and real authorized service evidence, plus native and independent or procedural obligations where applicable. Retain the original route or hold if a necessary obligation cannot be established.

## Exercise 9. Interpret a favorable rebuild study

The Nix study establishes high reported rebuildability for its sampled historical package instances under the study's available cached inputs, and separately reports lower byte reproducibility. Rebuildability concerns completion; exact byte reproduction is a different measured endpoint. Neither independently establishes correctness, trusted producer identity, runtime behavior or actual release acceptance. The cache-assisted study cannot establish a complete cold reconstruction or a causal comparison against other package managers.

## Exercise 10. Find the missing environmental input

Predict the same-tree-clean-different-worktree classification will fail under CRLF injection: both clones can be clean with the same tree while their physical bytes are identical CRLF. Candidate/integrated exits remain 0/1; both normalized consumer checks still pass. The successor explicitly assigns each clone its checkout attribute and checks the literal bytes before accepting the control. For a byte-sensitive consumer, such as a checksum-based manifest verifier, normalized equality is insufficient. Linux configuration injection is a causal mechanism control, not execution on Windows or macOS. Native successor receipts must independently record source identity, platform, Git version, exact observations and exit status. Full credit requires distinguishing the historical failure, controlled remediation and outstanding native evidence; partial credit for identifying only the missing configuration.

## Exercise 11. Read a three-check gate

Read the rows in [`provenance-equivalence.json`](../../../proofs/results/provenance-equivalence.json).

| Row | Rejected at | Other checks | Recorded reason |
|---|---|---|---|
| C8 mislabelled, Linux x86_64 | provenance | identity and semantics pass | the rebuild under the claimed toolchain does not reproduce the digest; the output matches the oracle |
| C10 defective source, Linux x86_64 | semantics | identity and provenance pass | output `count=8 sum=31 max=3` |
| C5 batched, Python 3.11 | semantics | identity and provenance pass | exit 1 |

A gate that skips the semantic check promotes every row whose only failed check is semantics. In the file those are C5 on 3.11, C6, C10 and C11: four rows, each with identity and provenance true. C7 is still rejected, because its identity check fails. This agrees with the result receipt on [issue #14](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/14), which reports that the planted skip-semantics defect fails C6, C10, C5 on 3.11 and C11.

A provenance check that accepts the label without rebuilding promotes C8 alone. Its identity and semantics are both true, and the rebuild was the only thing that failed. C9 stays rejected, because the trusted-builder check runs before the rebuild. Note what C8 shows: the artifact works, so a gate that only observes behavior cannot tell that its stated origin is false.

The successful hosted run shows that no executed case deviated from its registration and that the tests passed. It does not show which cases executed. The script exits 0 when a compiler or interpreter is absent, recording those rows as NOT_RUN, and the dependent tests are skipped. The hosted receipt records the job's conclusion, not its rows. Before using the run for your targets, read the `executed` and `not_run` counts and the per-row targets in its output, confirm that Python 3.11, 3.12 and 3.13 each produced rows rather than NOT_RUN, or make the job fail when an expected target did not run. Then remember the remaining limits: the provenance check here is an unsigned local stand-in, and nothing was established for other platforms.

**Common mistake:** treating a green run, or a correct output, as evidence that every check ran and passed.

## Self-assessment

A strong answer states exactly what the source evidence establishes, identifies the target obligation and explains which mapping conditions hold. It distinguishes successful portable evidence from missing complementary evidence rather than choose local or hosted by preference. It recognizes both justified reuse and justified refusal.

[Return to Chapter 6](../chapters/06-execution-environment-equivalence.md)
