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

## Extension: two related files

The snapshot above binds one byte string. Many tasks consume several related files that are valid only together. A second constructed experiment, registered before it was run and kept separate from the fifteen trials above, asks which capture mechanisms admit a mixed-generation input, attribute the result to the wrong generation, or admit an input that is already stale when the decision is used.

Two files and a manifest live in a disposable directory. Generation 1 writes `alpha` and `one`; generation 2 writes `beta` and `two`. Each file starts with its generation label, and the writer updates the left file, then the right file, then the manifest, which records the generation and a SHA-256 digest of each file. The writer is deliberately not atomic. The task output joins the two payloads in uppercase. The oracle is a literal lookup of the two coherent outputs; any other output is mixed. Writes are injected at named phases by a deterministic schedule. There are no threads, timers or real concurrency.

Four mechanisms are compared. M1 reads both files and accepts if they exist. M2 hashes both files before and after the reads and accepts if nothing changed. M3 reads the manifest first and accepts only if both files match its digests and generation labels. M4 holds if any write occurred during capture or the two labels disagree. A missing right file held under every mechanism in its schedule, and so did a left file with no generation label, which a separate test checks. Other malformed labels, and malformed content in the right file, were not shown to hold: in the retained implementation some of those stop the run with an error rather than a recorded hold, so they are outside what this experiment establishes.

![Constructed two-file capture outcomes by schedule and mechanism](../../figures/03-snapshot-coherence.svg)

| Mechanism | Accepted / 9 | Mixed | Misattributed | Stale at admission | Valid files held |
|---|---:|---:|---:|---:|---:|
| M1 sequential | 8 | 3 | 3 | 3 | 0 |
| M2 pre/post | 7 | 2 | 1 | 2 | 0 |
| M3 manifest | 4 | 0 | 0 | 1 | 1 |
| M4 conservative | 4 | 0 | 0 | 1 | 1 |

The columns overlap and are not additive. The nine schedules are selected controls: a stable input, an update between the two reads, a writer stopped after the left file, an A-B-A change to the right file, a missing file, an update after the decision, an identical rewrite during capture, an update completed before capture, and a manifest that claims a generation its files do not have.

Pre/post validation is not a multi-file snapshot. It held the update between reads, but it admitted the half-written state because nothing changed during capture, and it admitted the A-B-A change because the bytes were restored before the second observation. In the half-written case M2 attributed the result correctly to the generations it actually read; the input was still mixed. The literal oracle rejected every mixed output that M1 or M2 admitted and no coherent one.

The manifest-bound mechanism held every mixed state, but the result depends on what it checks. With its digest check removed, the registered schedules produced the same decisions, because none of them changes a file's bytes without also changing its label; the planted defect went undetected. An exploratory schedule added after the registered run replaces the right file with different content that keeps the generation-1 label and restores it afterwards. M1 and M2 accept that output and the oracle rejects it; M3 with digests and M4 hold it. The exploratory schedule is labelled as such in the code, output and tests and is not part of the registered claim.

Holding has a cost. M4 held an identical rewrite of valid bytes because its journal recorded a write; M3 held valid files because the manifest was wrong, which is the intended behaviour when the manifest is the authority. Finally, every mechanism admitted a coherent input that a later update made stale before the decision was used. A correct capture establishes what was consumed. Whether it still applies at the moment of admission is a separate check.

The same author wrote the fixture, mechanisms, oracle and predictions, so agreement with the registered table shows the implementation does what was registered. The independent parts are the literal oracle and the planted defects. The experiment establishes no atomic snapshot from sequential hashing and no filesystem, cache, provider or concurrent-writer behaviour.

## Reproduce

From the repository root with Python 3.10+ and standard library:

```sh
python proofs/input_binding.py
python -m unittest discover -s proofs -p test_input_binding.py
python -O -m unittest discover -s proofs -p test_input_binding.py
python proofs/snapshot_coherence.py --exploratory
python -m unittest discover -s proofs -p test_snapshot_coherence.py
python -O -m unittest discover -s proofs -p test_snapshot_coherence.py
```

The [experiment](../../../proofs/input_binding.py), [schedule-specific test](../../../proofs/test_input_binding.py), [raw output](../../../proofs/results/input-binding.json) and [inactive workflow example](../../../workflows/26-input-consumption-binding.yml) are included. Recorded environment: Linux 6.18.64 x86-64, glibc 2.41, CPython 3.13.5. Both normal and optimized experiment invocations emitted identical JSON; the schedule-specific unittest passed in both modes. Raw output SHA-256: 2ff24ebb0321e29aa8c20d96ea39917525772ad4da55658a2920262ea7441080. No hosted execution is claimed. This checksum verifies the captured output, not independent provenance.

For the two-file extension, the [experiment](../../../proofs/snapshot_coherence.py), [registered-table test](../../../proofs/test_snapshot_coherence.py), [raw output](../../../proofs/results/snapshot-coherence.json) and [inactive workflow example](../../../workflows/27-snapshot-coherence.yml) are included, and the figure is generated from the raw output by [build_experiment_figures.py](../../figures/build_experiment_figures.py). The pre-registration and result receipt are on [issue #11](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/11). The extension's raw output was reproduced byte for byte on 12 December 2026 with CPython 3.13; no hosted execution is claimed.

[Return to Chapter 3](../chapters/03-change-propagation.md)
