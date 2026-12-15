# Chapter 6 supplement: artifact trust and secure delivery patterns

## Question and boundary

When a consumer receives an artifact and some evidence about it, which mechanism lets it refuse an artifact that should not be trusted? And what does an accepted artifact then establish? This page reports a new author-side constructed experiment that compares four consumer policies on the same twelve evidence cases. It is not a replay of a studied repository, an evaluation of any signing product, or a measurement of attack frequency. The historical evidence in [Chapter 6](../chapters/06-execution-environment-equivalence.md) is unchanged. That evidence includes the Ed25519 wheel/boundary controls and the retained-pin comparison in [Section 7](../chapters/06-execution-environment-equivalence.md#7-trusted-evidence-and-legitimate-authority). This experiment adds to it and replaces none of it.

The [SLSA v1.2 guidance on verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts) lists checks for a consumer. The consumer verifies the provenance envelope's signature against its roots of trust. It checks that the statement's subject matches the artifact digest, and that the predicate type is the expected one. It looks up the builder identity among trusted builders. Then it compares the canonical source repository, build type and external parameters with expected values. The [GitHub artifact attestation documentation](https://docs.github.com/en/actions/concepts/security/artifact-attestations) says that attestations are not a guarantee that an artifact is secure, and that generating them gives no benefit unless someone verifies them. Those two contracts motivate the cases below. The experiment does not implement either contract, its formats, or its trust roots.

[NIST SP 800-204D](https://www.nist.gov/publications/strategies-integration-software-supply-chain-security-devsecops-cicd-pipelines) situates supply-chain security within the build, test, packaging and deployment stages of DevSecOps. The [SLSA v1.2 build-provenance specification](https://slsa.dev/spec/v1.2/build-provenance) defines the subject and build-description fields of a provenance statement; the recorded dependency list is best effort through Build L3. These are useful external contracts, not evidence that this teaching fixture implements them or that dependency closure has been established.

## Mechanism scope and cryptographic assumptions

Read this section before the results. The fixture shows what a policy's decision rule checks. It shows nothing about how strong the cryptography is.

- **Digest.** The artifact identity is a SHA-256 digest of the artifact bytes, computed with Python's `hashlib`.
- **"Signature".** Both the artifact and the provenance statement are authenticated with HMAC-SHA256, from Python's `hmac` module. HMAC is a symmetric message authentication code. Anyone who can verify a MAC holds the same key and can therefore also produce one. This is not public-key signing. It has no non-repudiation, and it cannot separate producer and verifier as principals.
- **Keys.** There is one trusted key, under the key id `release-key`. It is a fixed byte string written in the public source file, so it is a demonstration key and not a secret. The "untrusted" key in case S6 is a second fixed string under the same key id. One key authenticates the artifact MAC and every provenance statement, whichever builder the statement names.
- **Envelope.** The envelope holds a key id, the base64 of the canonical JSON statement (sorted keys), and the MAC over those payload bytes. The verifier looks up the key id in its trusted map, decodes the payload, and compares MACs with `hmac.compare_digest`. This is not the DSSE or in-toto envelope format, and the statement is not SLSA provenance. No real verifier would accept either.
- **Builder identity.** The builder is a string inside the statement, so it is self-asserted under the shared key. M4's builder check catches a key holder who truthfully records a developer machine (S7) or a look-alike id (S11). It cannot catch a key holder who records a false builder. In SLSA, the roots of trust bind a builder identity to its signing identity. That binding is absent here.
- **Time.** The clock is a stipulated constant (1,000,000 seconds), and issue and expiry times are fixture fields. No public specification cited here is claimed to require an expiry field. The fixture uses one to test how a policy handles stale evidence. The SLSA verification page cited above describes no expiry check.
- **Not exercised:** public-key signatures, key generation, storage, rotation and revocation, certificate chains, keyless or OIDC-based signing, transparency logs, timestamp authorities, isolation of the builder, and any hosted attestation service.

The [module docstring](../../../proofs/artifact_trust.py), the `crypto_boundary` field of the [raw results](../../../proofs/results/artifact-trust.json) and the test `test_boundary_stated` all record the HMAC stand-in.

## Method

A producer builds a small Python source artifact and a provenance statement. The statement has these fields: a subject (name and digest), a builder id, a source repository and ref, a predicate type and version, and issue and expiry times. Twelve cases each change one thing from a valid release. The same author fixed the correct decision for each case in a pre-registration before writing any code.

Four consumer policies decide each case:

| Policy | Accepts when | Rung |
|---|---|---|
| M1 pinned digest | the artifact digest equals the digest pinned from the last accepted release (v1.0) | integrity against a pin |
| M2 artifact MAC | the artifact carries a valid MAC under a trusted key | authenticity of the bytes |
| M3 provenance, no policy | provenance is present, its MAC is valid under a trusted key, and its subject digest equals the artifact digest | binding evidence to these bytes |
| M4 provenance with policy | M3, plus an exact-match builder allow list, the expected source repository and ref, issue ≤ clock < expiry, and a known predicate type and version with exact types; an unknown predicate is rejected with reason `unknown predicate` | policy on who, where, when and what kind |

A *miss* is an accept where the correct decision is reject. A *false positive* is a reject where the correct decision is accept. S12 is not scored. It is a valid release whose code fails its own functional test. Every case is also passed to that functional test, which runs the artifact's code on one probe. Because the experiment built those bytes itself, executing them is safe here.

## Results

![Constructed artifact-trust fixture: twelve evidence cases by four consumer policies. Each cell gives the decision and the policy's recorded reason. Cells are colored by whether the decision is correct, a miss or a false positive. Totals are 4 misses and 1 false positive for M1, 7 misses for M2, 5 misses for M3, and none for M4.](../../figures/06-artifact-trust.svg)

| Case | Evidence | Correct | M1 | M2 | M3 | M4 (reason) | Own test |
|---|---|---|---|---|---|---|---|
| S1 | valid release | accept | accept | accept | accept | accept | pass |
| S2 | artifact bytes altered after production | reject | reject | reject | reject | reject (subject digest differs from artifact) | fail |
| S3 | valid provenance for a different artifact | reject | **accept** | **accept** | reject | reject (subject digest differs from artifact) | pass |
| S4 | provenance missing | reject | **accept** | **accept** | reject | reject (provenance missing) | pass |
| S5 | provenance expired | reject | **accept** | **accept** | **accept** | reject (provenance expired) | pass |
| S6 | artifact and provenance from an untrusted key | reject | reject | reject | reject | reject (provenance MAC invalid) | pass |
| S7 | trusted key, builder is a developer machine | reject | reject | **accept** | **accept** | reject (builder not trusted) | pass |
| S8 | trusted key and builder, source is a fork | reject | reject | **accept** | **accept** | reject (unexpected source) | pass |
| S9 | legitimate new release | accept | *reject* | accept | accept | accept | pass |
| S10 | pinned artifact, unknown predicate type | reject | **accept** | **accept** | **accept** | reject (unknown predicate) | pass |
| S11 | look-alike builder id sharing the trusted prefix | reject | reject | **accept** | **accept** | reject (builder not trusted) | pass |
| S12 | valid release whose artifact has a functional bug | out of scope | reject | accept | accept | accept | fail |

Bold marks a miss and italics a false positive.

| Policy | Misses / 11 scored | False positives / 11 scored |
|---|---:|---:|
| M1 pinned digest | 4 (S3, S4, S5, S10) | 1 (S9) |
| M2 artifact MAC | 7 (S3, S4, S5, S7, S8, S10, S11) | 0 |
| M3 provenance, no policy | 5 (S5, S7, S8, S10, S11) | 0 |
| M4 provenance with policy | 0 | 0 |

All eleven scored rows and all four totals match the pre-registration. The posted correction to the registration fixed M2's total to 7 misses. One unscored cell did not match: the registration gave M1 "accept" for S12. A digest pin cannot accept any artifact other than the pinned one, and M1 rejected it. The output records the cell under `registration_errors` with the registered row (AAAA) and the observed row (RAAA). The fixture was not changed to fit the registration.

Five planted defects in M4 each change a registered decision and make the tests fail. Running the module with a defect name reproduces each one:

| Planted defect | Case it reopens | M4 misses |
|---|---|---:|
| `no_expiry_check` | S5 accepted | 1 |
| `builder_prefix_match` | S11 accepted | 1 |
| `missing_as_pass` | S4 accepted | 1 |
| `unknown_as_pass` | S10 accepted | 1 |
| `subject_by_name` | S2 and S3 accepted | 2 |

## Interpretation

The four policies form a ladder, and each rung catches cases that the rung below it misses. A digest pin detects changed bytes, but a legitimate new release looks the same to it as a substituted one. It rejected S9, and it accepted the pinned bytes whatever their evidence said (S3, S4, S5, S10). A MAC over the artifact shows that a key holder produced these bytes. It says nothing about how, where or from what source they were built. Verified provenance binds a statement to these exact bytes. Without a policy, though, it accepts any statement that is true about the bytes: a developer machine, a fork, an expired statement, an unknown predicate. Only the policy rung decides whether the build that produced the bytes is acceptable.

Three details carry most of the weight. First, exact matching: a prefix match on the builder admitted the look-alike id `https://ci.example.test/builder.evil.test`. Second, explicit unknowns: missing or unrecognized evidence must be a reject, not a pass, as the `missing_as_pass` and `unknown_as_pass` defects show. Third, binding by digest, not by name: matching the subject by file name admitted tampered bytes. The predicate check also compares types exactly, because after JSON decoding `true == 1` and `1.0 == 1`. The test `test_predicate_version_type_is_exact` covers this.

S12 is the boundary. M2, M3 and M4 accept a release whose code fails its own functional test. Verified provenance says who built what, from where. It does not say that what they built is correct. A release decision that needs correctness needs separate evidence of qualification, bound to the same digest, and a policy that requires it. Chapter 6 makes the same point from the historical side: a provenance statement does not establish that a required test executed.

## What this does not establish

- **No certification or compliance claim.** Nothing here claims a SLSA build level, conformance with [NIST SP 800-218 (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final) or any other framework, a security audit, or a penetration test. M4 is a teaching policy, not a recommended production policy.
- **No cryptographic assurance.** The fixture demonstrates decision logic under a shared demonstration key. It says nothing about the strength of HMAC, SHA-256 or any signature scheme, and nothing about key management.
- **No field effect.** The twelve cases were chosen so that each one changes one thing. They are not a sample of incidents, and the totals are not a detection rate. A policy with zero misses here can still miss a case outside this set, such as a key holder who records a false builder.
- **One author.** The same author wrote the fixture, the oracle and the policies. The independent parts are the hand-written per-case oracle in the [tests](../../../proofs/test_artifact_trust.py) and the planted defects.
- **What is complementary to Chapter 6.** The Chapter 6 controls ran actual Ed25519 verification with two generated keys controlled by one principal. This fixture uses a symmetric MAC instead, so it is weaker on that axis. It adds consumer-policy cases that the historical controls did not separate. Neither one establishes independent administrative trust. The fixture also does not close the outstanding consumer attestation that Chapter 6 records for a historical case.

## Dependency and license boundaries

- The experiment imports only the Python standard library (`base64`, `hashlib`, `hmac`, `json`, `sys`). It downloads, installs and calls nothing external, and no network or real key is involved.
- The synthetic artifact has no dependencies. The fixture does not model dependency resolution or the provenance field `resolvedDependencies`. It also produces no dependency inventory, SBOM, vulnerability scan or license scan. Those obligations are open. A dependency or security-scanning template was deliberately deferred, because it would execute third-party scanner code that has not been qualified (see [issue #20](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/20)).
- The workflow template uses one external action, `actions/checkout`, pinned to a full commit SHA. Its own license and security terms apply to anyone who adopts it, and they were not reviewed for this page. The [workflow catalog notes](../../../workflows/README.md) say a pin is not a security audit.
- The workflow checker, [check_workflows.py](../../../proofs/check_workflows.py), needs the third-party package PyYAML. Without it, the check reports NOT_RUN and exits 2.
- This page and recorded results remain rights reserved. The listed fixture source, tests and workflow template are MIT licensed under the [repository's explicit license inventory](../../../LICENSES/MIT-files.txt). External dependencies retain their own terms. See [rights and licensing](../../../RIGHTS.md).

## Secure reference patterns in the templates

All the workflow templates in this repository follow the same restrictive pattern, and the local checker, [check_workflows.py](../../../proofs/check_workflows.py), enforces it statically. The checker's [regression tests](../../../proofs/test_check_workflows.py) plant one defect at a time in a copy of a template. They confirm that the check fails in both normal and `-O` mode.

| Pattern | What the checker requires | Planted defect it must catch |
|---|---|---|
| Inactive by default | the inactive-template header; the file is not under `.github/workflows/` | `missing_header`; test `test_template_in_active_directory_fails` |
| Least-privilege token | top-level `permissions: contents: read`; no job raises a permission above `read` | `write_permission`, `job_permission` |
| No secrets | no `secrets.` reference and no `secrets: inherit` | `secret_reference` |
| No privileged triggers | no `pull_request_target` or `workflow_run` | `privileged_trigger` |
| Pinned third-party code | every `uses:` pinned to a 40-hex commit SHA | `unpinned_action` |
| No persisted credentials | `actions/checkout` with `persist-credentials: false` | `persisted_credentials` |
| No expression injection | no `${{ }}` expression interpolated directly into a `run:` script; values pass through `env:` | `run_interpolation` |
| Bounded jobs | `timeout-minutes` on every job that runs steps | `missing_timeout` |

[Template 38](../../../workflows/38-artifact-trust.yml) follows every pattern. It runs on `workflow_dispatch` only, with `contents: read` and a pinned checkout that does not persist credentials. It runs the fixture and its tests in normal and `-O` mode. The workflow-level patterns and the consumer policy are separate controls. A least-privilege workflow can still admit an untrusted artifact. A strict consumer policy does not stop a workflow with write access and an injected expression from producing misleading evidence.

These are static checks on template text. They do not establish provider enforcement, branch protection, runner isolation or the absence of other injection routes. The hosted run cited below shows only that template 38 ran on GitHub-hosted runners on one date.

**Before copying template 38.** It demonstrates the fixture. It signs nothing, attests nothing and verifies no real artifact. An adopter who wants real provenance must make several changes:

- Replace the demonstration keys and envelope with a real signing and verification scheme and a trust root that someone is accountable for.
- Write the consumer policy against their own builder identities, source repositories, refs and predicate types, with exact matching and explicit unknowns.
- Decide how to handle freshness, revocation and key rotation.
- Execute an artifact only inside an isolated qualification environment, never before the trust decision. The fixture runs every case's code only because it built those bytes itself.
- Review the pinned action and plan to update its pin.

A provider attestation step uses an OIDC token, as the [GitHub attestation documentation](https://docs.github.com/en/actions/concepts/security/artifact-attestations) describes. Getting that token needs a permission beyond `contents: read`. Such a workflow therefore falls outside what this repository's checker accepts, and it needs its own review of permissions, triggers and which jobs hold the token.

## Exercise

A team's consumer currently uses M3. They propose adding only an expiry check, and they argue that the trusted key already proves the artifact came from their CI.

1. Using the retained results, list the cases that M3 plus an expiry check would still miss. For each one, name the M4 check that rejects it and the planted defect that would reopen it.
2. Explain why their argument about the trusted key fails in this fixture, and name the case that shows it most directly.
3. Would full M4 be enough to admit only correct releases? Name the case and the evidence that would have to be added.

## Worked solution

1. M3 misses S5, S7, S8, S10 and S11, and M4 records `provenance expired` only for S5. Each case changes one field from a valid release, so an expiry check alone removes only S5. Four misses remain:
   - S7: `builder not trusted`. None of the planted defects reopens it, because the developer-machine id does not share the trusted builder's prefix.
   - S8: `unexpected source`. No planted defect removes the source check. The per-case oracle test covers S8, and `test_source_ref_checked` exercises the same check with a wrong ref.
   - S10: `unknown predicate`, reopened by `unknown_as_pass`.
   - S11: `builder not trusted`, reopened by `builder_prefix_match`.

   The expiry check itself corresponds to `no_expiry_check`, which reopens S5. A partial policy with only expiry added would score 4 misses on these cases, not 0.
2. In the fixture, the one trusted key authenticates any statement, whatever builder or source it names. S7 is the most direct case: its MAC is valid under the trusted key, and M2 and M3 accept it, but its builder is `dev-laptop-17`. S8 (a fork source) and S11 (a look-alike builder) carry valid MACs too. Under a shared symmetric key, holding the key does not mean being the CI builder. A real scheme has to bind the builder identity to the signing identity through its trust roots. Even then, the consumer has to match the builder exactly against an allow list.
3. No. S12 is accepted by M4 (`policy satisfied`) although its `functional_check` is `fail`. Provenance establishes who built what, from where. It does not establish that the result works. The consumer would need evidence that the required qualification ran and passed on this exact digest, and a policy that requires that evidence. Its absence must hold or reject the artifact, not pass it. The fixture does not include such evidence, so the claim stays outside what this experiment establishes.

Check against the raw output:

```sh
python - <<'EOF'
import json
d = json.load(open("proofs/results/artifact-trust.json"))
for c in ("S5", "S7", "S8", "S10", "S11", "S12"):
    r = d["cases"][c]
    print(c, r["decisions"]["M3"]["decision"], r["decisions"]["M4"]["reason"], r["functional_check"])
EOF
python proofs/artifact_trust.py builder_prefix_match   # exits 1; deviation lists S11
```

**Common mistake:** treating a valid signature or MAC as evidence about the build or the behavior. It establishes which key produced these bytes, and nothing more.

## Reproduce

From the repository root with Python 3.10+ and the standard library:

```sh
python proofs/artifact_trust.py > /tmp/artifact-trust.json
cmp /tmp/artifact-trust.json proofs/results/artifact-trust.json
python -m unittest discover -s proofs -p test_artifact_trust.py
python -O -m unittest discover -s proofs -p test_artifact_trust.py
for d in no_expiry_check builder_prefix_match missing_as_pass unknown_as_pass subject_by_name; do
  python proofs/artifact_trust.py "$d" > /dev/null; echo "$d exit $?"   # each exits 1
done
python proofs/check_workflows.py > /dev/null; echo "check_workflows exit $?"   # needs PyYAML
python manuscript/figures/build_experiment_figures.py --check
```

The [experiment](../../../proofs/artifact_trust.py), [per-case tests](../../../proofs/test_artifact_trust.py), [raw output](../../../proofs/results/artifact-trust.json) and [inactive workflow template](../../../workflows/38-artifact-trust.yml) are included. The [figure module](../../figures/fig_06_artifact_trust.py) generates the figure from the raw output and fails if the per-case decisions do not add up to the retained totals.

On 14 December 2026, on Linux x86-64 with glibc 2.39 and CPython 3.13, the default run exited 0 and matched the retained output byte for byte in normal and `-O` mode. All 21 tests passed in both modes, each planted defect exited 1 with the deviations listed above, and the template check reported no failing template. Raw output SHA-256: f4f1af8d91614c6f7d66faf6e16e10e4dd47ba8f8cba1e6abedb7334f380af49. This checksum verifies the captured output, not independent provenance.

The [catalog qualification record](../../../docs/catalog-qualification.md) shows a hosted PASS for template 38 at candidate `5a41102` on 14 December 2026. That run used a copy that differed only by an added `pull_request` trigger, and its receipt is in the [hosted catalog results](../../../proofs/results/hosted-catalog.json). It shows that the fixture and tests ran to success on a GitHub-hosted runner. It does not qualify any signing, attestation or security property.

The pre-registration, its correction, the registration-error note and the result receipt are on [issue #20](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/20). The experiment was merged in [PR #43](https://github.com/MythologIQ-Labs-LLC/ci-cd/pull/43). Public sources are listed in the [bibliography](bibliography.md).

[Return to Chapter 6](../chapters/06-execution-environment-equivalence.md)
