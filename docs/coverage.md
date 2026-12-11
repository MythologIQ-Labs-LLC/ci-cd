# Coverage and development roadmap

The initial collection connects the manuscript to actual GitHub Actions template shapes and fresh local fixtures. It is a foundation, not exhaustive coverage of every CI/CD provider or workflow architecture.

| Chapter | Existing workflow examples | Remaining practical proof work |
|---|---|---|
| 1 Assurance | Serial, parallel, fan-in, evidence reuse | Independent oracle, false-success and common-mode controls |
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
