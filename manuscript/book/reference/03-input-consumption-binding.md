# Chapter 3 supplement: identity checks and mutable inputs

## Question and boundary

Does matching an input digest before and after execution establish that the task consumed the intended bytes? A controlled filesystem experiment challenges that proposition. This is a new author-side constructed experiment, not a replay of a studied repository or a benchmark of any build system. The original Chapter 3 results remain unchanged.

The extended journal version of the previously discussed [Build Systems à la Carte](https://doi.org/10.1017/S0956796820000088) separates rebuilding and scheduling and formalizes correctness relative to task semantics. [Riker](https://www.usenix.org/conference/atc22/presentation/curtsinger) models filesystem dependencies to preserve full-build effects under its stated model. An additional implementation contract, the [Bazel 8.3 command-line reference](https://bazel.build/versions/8.3.0/reference/command-line-reference), documents the danger of changing inputs during an action, including cache pollution. These sources motivate the boundary investigated here; the experiment neither runs nor evaluates any of those implementations.

## Method

One disposable local file begins with bytes alpha (A). Its SHA-256 is recorded as the claimed input identity. The task consumes bytes and converts them to uppercase. The oracle is a literal lookup for ALPHA and BETA, not a second call to the transformation. Five deterministic schedules move the file from A to beta (B) at specified points, with one A-B-A restoration. No actual parallel thread, timing race, cache service, network, credentials or external effect is used.

Three strategies are compared: pre-only, pre-post and snapshot. The first executes against the live file after recording its identity; the second additionally compares its post-execution content to the initial bytes and holds on mismatch; the third captures the immutable byte string and consumes that exact string. For each accepted result, compare against both the pinned input and the live file at the final observation. An output can be correctly attributed to its pinned subject but stale relative to current live state. Holding is not a successful delivery.

| Mutation schedule | Pre-only (accepted / misbound / stale) | Pre-post | Snapshot |
|---|---|---|---|
| Stable | yes / no / no | yes / no / no | yes / no / no |
| Before read | yes / yes / no | hold / — / — | yes / no / yes |
| A-B-A | yes / yes / yes | yes / yes / yes | yes / no / no |
| After read | yes / no / yes | hold / — / — | yes / no / yes |
| After check | yes / no / yes | yes / no / yes | yes / no / yes |

| Strategy | Accepted / 5 | Accepted but misbound / 5 | Accepted but stale relative to final live state / 5 |
|---|---:|---:|---:|
| Pre-only | 5 | 2 | 3 |
| Pre-post | 3 | 1 | 2 |
| Snapshot | 5 | 0 | 3 |

The two error columns overlap; they are not additive failure counts. The five schedules are intentionally selected controls, not sampled incidents or probabilities.

## Results and interpretation

The A-B-A counterexample disproves the unconditional claim that equal pre/post content establishes consumed identity. An intervening read can observe B and still end with A. A captured immutable value binds the result to A in this fixture; it does not establish applicability to a later B. Rechecking a mutable value once also cannot prevent a mutation after that check. The distinction matters when attributing a result to an artifact, using cached evidence, or admitting an effect. A system should establish which input was consumed, then separately establish applicability and current authority at the relevant decision/effect boundary.

The snapshot is one immutable byte string, not a claim that sequentially copying several files creates an atomic multi-file snapshot. The experiment excludes adversarial writers, OS-specific filesystem semantics, dependency discovery, toolchain drift, untrusted producers, policy revocation, concurrent mutation, remote caches and native provider enforcement. The same author designed the scenario and oracle. No claim of speed, comparative lifecycle cost, universal safety or production prevalence follows.

## Reproduce

From the repository root with Python 3.10+ and standard library:

```sh
python proofs/input_binding.py
python -m unittest discover -s proofs -p test_input_binding.py
python -O -m unittest discover -s proofs -p test_input_binding.py
```

The [experiment](../../../proofs/input_binding.py), [schedule-specific test](../../../proofs/test_input_binding.py), [raw output](../../../proofs/results/input-binding.json) and [inactive workflow example](../../../workflows/26-input-consumption-binding.yml) are included. Recorded environment: Linux 6.18.64 x86-64, glibc 2.41, CPython 3.13.5. Both normal and optimized experiment invocations emitted identical JSON; the schedule-specific unittest passed in both modes. Raw output SHA-256: 2ff24ebb0321e29aa8c20d96ea39917525772ad4da55658a2920262ea7441080. No hosted execution is claimed. This checksum verifies the captured output, not independent provenance.

[Return to Chapter 3](../chapters/03-change-propagation.md)
