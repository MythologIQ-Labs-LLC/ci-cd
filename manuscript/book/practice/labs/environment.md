# Laboratory 3: Execution environment equivalence

*Public working manuscript, based on v0.20. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

*Executable instructional fixture*

Read alongside [Harbor Dispatch decision 6](../harbor-dispatch-case.md), [Chapter 6](../../chapters/06-execution-environment-equivalence.md) and [Laboratory 1](assurance.md). This fixture executes actual local Python archives built from a common program with deliberately varied payload bytes and ZIP metadata. It is not a native installation test, cross-platform qualification or performance experiment. The intended consumer proposition is deliberately narrow: exit zero and the normalized stdout value ready.

## Run offline

Python 3.10+ standard library only. From this directory:

    python environment_lab.py
    python -m py_compile environment_lab.py

Compare semantic JSON with [the retained output](environment_lab_expected.json):

    python -c "import json, subprocess, sys; a=json.loads(subprocess.check_output([sys.executable,'environment_lab.py'])); b=json.load(open('environment_lab_expected.json',encoding='utf-8')); sys.exit(0 if a==b else 1)"

The program uses a temporary directory and cleans up its archives. It builds five archive variants and one repeat build. ZIP CRC validation runs for each build; SHA-256 is calculated from actual archive bytes. Each of seven cases invokes the current Python interpreter in an isolated-mode subprocess with a ten-second timeout. The parent environment is inherited except for the explicit HARBOR_MODE override; isolated interpreter mode is not hermetic isolation. No credentials, dependencies, external services or hosted CI are required.

## Predict before running

| Scenario | Same artifact as baseline | Exit | Output | Intended proposition |
|---|---|---:|---|---|
| Baseline | Yes | 0 | ready | Supported |
| Different working directory | Yes | 0 | ready | Supported |
| Changed environment mode | Yes | 0 | READY | Contradicted |
| CRLF payload | No | 0 | ready | Supported |
| Changed archive timestamp metadata | No | 0 | ready | Supported |
| Wrong payload | No | 0 | wrong | Contradicted |
| Missing payload | No | 1 | MISSING_PAYLOAD | Contradicted |

Every archive passes its CRC integrity check. Two cases exit zero but fail the separate consumer oracle. The changed-mode case uses exactly the baseline artifact; its environmental input changes. The CRLF and metadata cases have different archive hashes yet preserve the specified consumer output. This does not establish equivalence for all workloads or acceptance requirements.

## Examine identity and the oracle

The five identity comparisons establish same-input rebuild digest equality in this interpreter and host, differing CRLF and metadata archive digests, unequal literal LF/CRLF fixture payload bytes, and equal payloads under the specified CRLF-to-LF normalization. Payloads are explicitly constructed bytes, not inferred from checkout settings. That avoids depending on the Git EOL configuration issue documented in Chapter 6, but does not reproduce or close that Git experiment.

A successful rebuild can establish a bounded reproducibility proposition. An archive CRC check can establish internal integrity under its limited contract, not authenticity or semantic correctness. A matching SHA-256 can establish byte identity given trusted custody, not behavioral equivalence under altered runtime inputs. A zero exit does not establish that stdout satisfies the requirement. The fixture uses stdout normalization (rstrip of CR/LF) and an application that normalizes CRLF, not a raw byte-for-byte stdout oracle.

## Exercises

1. In a disposable copy, predict the changed-mode result, then alter the caller's expected proposition to allow uppercase. Explain why this changes the acceptance contract, not the observed bytes. Do not weaken a real requirement merely to obtain PASS.
2. Add a byte-sensitive payload obligation, comparing the payload bytes independently of normalized stdout. Explain why the CRLF case can pass one obligation and fail another.
3. Add another metadata variant or a benign working-directory change. Predict which identity and behavior properties remain unchanged; check each actual result separately.
4. Specify what would be needed to qualify the actual Windows uploader in Harbor Dispatch: exact installer/package, supported OS and target configuration, actual installation and operation, relevant workload and oracle, producer trust, applicable authority. Identify which parts of this lab cannot supply that evidence.

These reader exercises have not been executed as successor tests by the author. Completion requires a retained output and change diff, an explanation of the two false-green cases and the difference between digest identity and behavioral equivalence, plus a justified boundary for evidence transfer.

## Instructor notes

1. Changed mode returns READY with exit zero. Under the original proposition it fails; broadening the oracle changes the claim, not the bytes or behavior. Approve a new contract only when warranted.
2. CRLF and LF payloads differ in raw bytes but normalize to the same stdout. A byte-equality obligation fails even though the narrow normalized-output obligation passes.
3. A metadata-only change can change archive digest while leaving output unchanged. A benign working-directory change can leave both unchanged. Verify each property independently; neither implies universal equivalence.
4. Use the actual supported target and exact artifact, install and invoke it, observe the consumer's required behavior under relevant workloads and verify legitimate authority and evidence custody. The Python archive cannot substitute for that target.

A passing baseline replay is a determinism and expected-output check, not independent model validation. The notes explain predicted outcomes; learner modifications still need their own verification.

[Source](environment_lab.py) · [Expected output](environment_lab_expected.json) · [Lab 2](cadence.md) · [Contents](../../README.md)

Next: [Laboratory 4 — Deployment containment and verified recovery](recovery.md).
