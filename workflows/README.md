# Workflow reference catalog

These are **inactive GitHub Actions examples**, not a universal production configuration. They are intentionally located outside `.github/workflows/`. Each is a separate file so the reader can inspect the actual event, job graph, permissions and failure handling. The included local proofs are constructed demonstrations of decision rules, not reproductions of historical experiments and not hosted workflow qualification.

## Choose a pattern

| Example | Shape | Manuscript chapter(s) | Local fixture | Limitation |
|---|---|---|---|---|
| [01-serial-baseline.yml](01-serial-baseline.yml) | Serial full qualification | 1 | `assurance` | One job, serial steps; representative fixture, not a full product suite. |
| [02-parallel-fanout.yml](02-parallel-fanout.yml) | Independent parallel checks | 1, 5 | `assurance, invalidation, equivalence` | Separate evidence surfaces; do not treat unrelated passes as independent assurance without checking shared oracles. |
| [03-required-fanin.yml](03-required-fanin.yml) | Stable fan-in gate | 1, 5, 9 | `assurance` | Require the stable gate in branch policy; skipped, missing, cancelled and failed obligations must not admit. |
| [04-bounded-matrix.yml](04-bounded-matrix.yml) | Bounded qualification matrix | 2, 4, 6 | `assurance, equivalence, invalidation` | Max-parallel bounds this matrix, not global runner spend. |
| [05-scoped-routing.yml](05-scoped-routing.yml) | Change-aware qualification with stable gate | 2, 3 | `routing, invalidation` | Illustrative classifier checked out from candidate; production required policy must bind a trusted classifier, exact tested merge state, complete diff, and actual suites. Unknown falls back to full. |
| [06-merge-queue.yml](06-merge-queue.yml) | Merge-group qualification | 2 | `batching, assurance` | Requires configured GitHub merge queue and required checks; the workflow does not configure batching or prove merge queue economics. |
| [07-latest-advisory.yml](07-latest-advisory.yml) | Latest-only advisory validation | 2, 4, 5 | `capacity` | Only safe for supersedable work with no external side effects; do not require a cancelled run as an admission receipt. |
| [08-serialized-effect.yml](08-serialized-effect.yml) | Serialized deployment-shaped workflow | 5, 7 | `idempotency, authority` | No real deployment. Default concurrency can replace pending runs; not FIFO or exactly-once. Receiving-side idempotency is still necessary. |
| [09-reusable-qualify.yml](09-reusable-qualify.yml) | Reusable qualification contract | 5 | `assurance` | Install with 10-reusable-caller.yml; restrict call contract and review pinned cross-repository references. |
| [10-reusable-caller.yml](10-reusable-caller.yml) | Reusable caller and final gate | 5 | `assurance` | Copy both templates under the exact specified names; reusable job permission cannot be elevated by caller. |
| [11-classified-retry.yml](11-classified-retry.yml) | Bounded classified retry | 5 | `retry` | Runs a deterministic retry fixture; production transient classification must be explicit, bounded and safe to repeat. |
| [12-evidence-reuse.yml](12-evidence-reuse.yml) | Identity-bound evidence reuse | 1, 3, 8 | `reuse` | No cache hit is a proof of adequacy; fixture excludes external receipt authentication and undiscovered dependencies. |
| [13-build-once-promote.yml](13-build-once-promote.yml) | Build once, verify, promote exact artifact | 6, 7 | `artifact` | Digest verifies content relative to manifest, not signer or independent provenance. No real promotion side effect. |
| [14-cross-platform-equivalence.yml](14-cross-platform-equivalence.yml) | Cross-platform contract matrix | 6 | `equivalence` | Runner labels are mutable; validate actual runtime/toolchain and match target evidence. Cross-platform runs not yet executed. |
| [15-simulated-rollback.yml](15-simulated-rollback.yml) | Release-shaped staged recovery | 7 | `recovery, artifact` | No deployment or rollback credentials; fixture rejects incomplete restoration. Real recovery must verify state and external effects. |
| [16-agent-budget-admission.yml](16-agent-budget-admission.yml) | Agent capacity and budget admission | 4, 8 | `capacity` | Local fixture, not distributed quota enforcement. Real admission must reserve atomically and recheck at execution. |
| [17-authorization-recheck.yml](17-authorization-recheck.yml) | Stale authority and receiving-side checks | 9 | `authority, idempotency` | Separate authorization and effect jobs illustrate a race; production receiver must recheck current authority and bind it to the exact effect. |
| [18-shadow-migration.yml](18-shadow-migration.yml) | Incumbent/successor comparison | 5, 10 | `migration` | Two jobs emit constructed outcome rosters; comparison consumes both, retains differences, and never authorizes transfer. The candidate is deliberately permissive. Production requires independently authenticated observations. |
| [19-scheduled-drift.yml](19-scheduled-drift.yml) | Periodic evidence drift audit | 3, 8 | `reuse, invalidation` | Schedule activates only after installation on default branch; audits do not automatically authorize effects or reuse. |
| [20-delivery-vs-deployment.yml](20-delivery-vs-deployment.yml) | Separate delivery from controlled deployment | 7, 9 | `artifact, authority` | Environment must be configured by owner for reviewer requirements. No external deployment; an environment name alone is not approval. A run creates the environment if missing and records a GitHub deployment with status objects in this repository. |
| [21-dependency-closure.yml](21-dependency-closure.yml) | Dependency graph invalidation | 3 | `invalidation` | Incomplete graph produces HOLD in fixture; graph correctness is separate from reachability. |
| [22-economics-batching.yml](22-economics-batching.yml) | Cadence and cost comparison | 2, 8 | `batching` | Constructed arithmetic; no measured runner cost, queue delay or production throughput. |
| [23-effect-idempotency.yml](23-effect-idempotency.yml) | Duplicate effect and conflicting request | 5, 9 | `idempotency` | In-memory model only; real durable storage needs atomicity, retention and concurrency controls. |
| [24-method-evaluation.yml](24-method-evaluation.yml) | Constructed evaluation of advisory decisions | 10 | `assurance, migration` | Method illustration, not evaluation or endorsement of a specific product. |
| [25-interval-accounting.yml](25-interval-accounting.yml) | Aggregate, union, overlap and envelope accounting | 2, 8 | `intervals.py` | Constructed intervals, not actual runner billing, queue delay or critical-path measurement. |
| [26-input-consumption-binding.yml](26-input-consumption-binding.yml) | Controlled mutable-input binding | 3, 6 | `input_binding.py` | Constructed schedules; not production cache or concurrency qualification. |
| [27-snapshot-coherence.yml](27-snapshot-coherence.yml) | Multi-file snapshot coherence under injected writes | 3 | `snapshot_coherence.py` | Constructed two-file fixture with a deterministic writer; no real concurrency, filesystem or cache semantics; sequential hashing is not an atomic snapshot. |
| [28-detector-overlap.yml](28-detector-overlap.yml) | Detector overlap, common-mode false success and missing results | 1 | `detector_overlap.py` | One constructed obligation and fault roster by one author; no fault frequency, production detection rate or timing. A copier must supply real detectors and an independent oracle. |
| [29-cadence-treatments.yml](29-cadence-treatments.yml) | Serial, batch, speculative and supersession treatments at matched obligations | 2 | `cadence_treatments.py` | Virtual time and execution units, not runner-minutes or bills. A real merge queue still needs its provider checked for grouping, `merge_group` triggering, required-check matching, cancellation and what happens to an ejected change. |
| [30-admission-queues.yml](30-admission-queues.yml) | Bounded, unbounded and fair admission under accelerated arrival, plus a durable admission journal with restart, crash and cancellation | 2 | `admission_queues.py` | Virtual time and constructed requests; the journal is a local file. A real admission service still needs its own storage durability, concurrency control between writers and measured service times. |
| [31-pipeline-retries.yml](31-pipeline-retries.yml) | No retry, blind, classified, idempotent and review-gated retry over a small pipeline with an aggregating gate and one effectful publish | 2 | `pipeline_retries.py` | Virtual time and scripted outcomes. The unit tests fail on an aggregation that passes on any job, one that counts unfinished jobs as passed, a classifier that retries assertions, a publish that ignores its idempotency key and an over-capacity pool. A real pipeline still needs its own failure classification checked against its tools, and its effects keyed at the destination. |

## Try safely

From the repository root, with Python 3.10+ installed:

```sh
python proofs/patterns.py all
```

The command uses only the standard library and prints a JSON object with 13 named constructed results. For instance, `assurance.deny_incomplete` is `true` and `retry.assertion_retried` is `false`. Read [proof scope](../proofs/README.md) before treating the output as evidence.

To try a hosted example, first inspect the YAML and choose a **disposable test repository** containing the proof harness. Copy only the selected file into `.github/workflows/`; the reusable caller requires its paired reusable file. Check runner availability, action compatibility, repository settings, cost and security policy before activation. Templates with `pull_request`, `merge_group` or `schedule` triggers start automatically when their trigger becomes applicable. Do not copy these indiscriminately into a production repository.

External actions are pinned to specific commit SHAs resolved from their upstream `v4` tags at authoring time. Pins are not a security audit or a guarantee of current support. Update intentionally after reviewing release notes and source. All templates use read-only contents permissions and no secrets; they do not deploy anything. Some GitHub features require plan or repository settings. See [GitHub Actions workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions) for current platform semantics.
