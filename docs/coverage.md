# Coverage and development roadmap

The initial collection connects the manuscript to actual GitHub Actions template shapes and fresh local fixtures. It is a foundation, not exhaustive coverage of every CI/CD provider or workflow architecture.

| Chapter | Existing workflow examples | Remaining practical proof work |
|---|---|---|
| 1 Assurance | Serial, parallel, fan-in, evidence reuse, detector overlap, bounded fuzzing | Independent oracle, false-success and common-mode controls |
| 2 Cadence | Matrix, routing, merge queue, cancellation, batching | Actual queue measurements, failure isolation and varied workload mixes |
| 3 Invalidation | Routing, dependency closure, receipt reuse, drift audit | Trusted change classifier, hidden inputs and graph completeness |
| 4 Agent saturation | Bounded matrix, latest-only, budget admission | Concurrent producers, durable admission, queue saturation and maintenance load |
| 5 Complexity | Fan-out/fan-in, reusable calls, retries, serialization, migration, idempotency | Artifact contention, race injection, failure taxonomy, robust shadow comparisons |
| 6 Environment | Cross-platform matrix, artifact qualification, receipt identity | Pinned native environments, semantic equivalence and negative transfer tests |
| 7 Product quality | Build once/promote, staged recovery, delivery/deployment split | Actual sandbox deployments, readback, failure injection, rollback state |
| 8 Economics | Batching, capacity, reuse, drift audit | Reproducible cost models, measured billing intervals and portfolio allocation |
| 9 Governance | Stable gate, authority recheck, idempotency, environment control | Receiving-side authority, signed evidence, revocation, protected branch policy |
| 10 Method evaluation | Constructed advisory evaluation, shadow migration | Prespecified comparison, independent evaluation and alternative strategies |

Additional families to develop as independently qualified patterns include monorepo selective pipelines, reusable composites, immutable provenance and attestations, dependency and security scanning, versioned caches, release signing, canary and blue-green rollout, database expand/contract migration, rollback and roll-forward, progressive deployment, multi-provider CI adapters, and multi-agent scheduling. Their absence is explicitly tracked here; the initial templates are not represented as implementations of these remaining families.

## Claim-to-example qualification

Treat the reference collection as a reproducible companion to the manuscript. Preserve original experiments and their limitations separately from new demonstrations. Each example should identify the claim, assumptions, positive/adverse controls, measured or constructed inputs, oracle, expected result and execution environment. No organization-specific repository, secret, deployment target or paid service is required by the local demonstrations. GitHub Actions templates remain provider-specific adapters, not provider-independent execution guarantees.

| Manuscript proposition | Demonstration | Current boundary |
|---|---|---|
| Chapters 2 and 8: summed job intervals are distinct from the elapsed envelope and covered union | [Interval accounting](../proofs/intervals.py), [tests](../proofs/test_intervals.py), [workflow](../workflows/25-interval-accounting.yml) | Local finite constructed cross-check; no actual provider billing or queue inference |
| Chapter 1: skipped, failed or missing obligations must not admit | [Assurance fixture](../proofs/patterns.py), [fan-in workflow](../workflows/03-required-fanin.yml) | Local fixture; hosted check semantics require separate qualification |
| Chapters 5 and 10: compare actual observations before transferring a control | [Shadow comparison](../proofs/shadow_compare.py), [workflow](../workflows/18-shadow-migration.yml) | Local constructed positive/adverse comparisons; hosted output transport untested |

Extend this mapping with discriminating tests for additional claims rather than treating the presence of a YAML example as proof. Real historical data, local reproducibility and hosted execution must remain separate evidence classes.

### Input-consumption binding

[Chapter 3 supplement](../manuscript/book/reference/03-input-consumption-binding.md) adds a controlled file-mutation experiment, fifteen schedule-specific observations and [workflow 26](../workflows/26-input-consumption-binding.yml). The fixture exposes A-B-A misbinding under pre/post validation; immutable captured bytes establish only their own subject. Multi-file atomicity, actual concurrent execution and hosted qualification remain open.
