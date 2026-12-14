# Provider portability

The templates in [workflows/](../workflows/README.md) are written for GitHub Actions. The ideas they teach
(a fail-closed gate, serialized effects, bounded retries, build once and promote) carry to other CI/CD
systems, but the mechanisms do not carry unchanged. This page compares the mechanisms the catalog relies on
with GitLab CI/CD and Azure Pipelines, using only what each provider's own documentation says.

Every row was read in the provider's documentation on 12 December 2026 and is listed under Sources. Where
the documentation read did not settle a point, the row says **not established** rather than filling the gap
from memory. Behaviour changes between product versions, so re-read the sources before relying on a row, and
re-run the template's own qualification on the provider you adopt.

None of this was run on GitLab or Azure. The hosted evidence in
[catalog qualification](catalog-qualification.md) is GitHub Actions evidence only.

## Fan-in gates and skipped work

The catalog's central rule is that a gate must admit only when every required upstream result succeeded, and
that skipped, failed, cancelled or missing results must not admit (templates 03, 05 and 10).

| Point | GitHub Actions | GitLab CI/CD | Azure Pipelines |
|---|---|---|---|
| Default when an upstream job fails or is skipped | Jobs that need it are skipped unless their condition says otherwise. | Jobs in later stages do not start when a job fails. For `needs`, the effect of a failed or skipped needed job is **not established** from the pages read. | A job or stage runs by default only if all its direct and indirect dependencies completed and succeeded. |
| How a gate runs after a failure | `if: ${{ always() }}` on the gate, then the gate itself inspects `needs.<job>.result`. | `when` on the job; the meaning of each value relative to failed `needs` is **not established** from the pages read. | `condition: always()` or `succeededOrFailed()` on the gate, which must then check each dependency itself. |
| Trap the catalog guards against | A gate with `always()` that only checks for `failure` admits a skipped or cancelled job. | `allow_failure: true` makes a failed job count as successful, so a gate that trusts the pipeline status admits it. | A custom `condition` replaces the default, so the job can run even when the run is cancelled; Microsoft's own example adds `succeeded()` to the condition. |
| Cancellation | **Not established** from the pages read; the catalog's gates treat a cancelled result as not admitting. | Not covered here. | `always()` runs even when cancelled; `succeededOrFailed()` does not. Microsoft advises a cancel timeout when conditions can run after cancellation. |

The portable rule: write the gate so that it names each required result and admits only on success, and
check that rule with a truth table on the target provider, as `proofs/check_workflows.py` does for GitHub.

## Serialized effects and cancellation

Templates 07 and 08 separate advisory work, which may be cancelled when superseded, from effect-shaped work,
which must not be cancelled mid-effect.

| Point | GitHub Actions | GitLab CI/CD | Azure Pipelines |
|---|---|---|---|
| Mechanism | `concurrency` group on a workflow or job | `resource_group` on a job | Exclusive lock check on a protected resource, with `lockBehavior` on a stage or pipeline |
| Guarantee | At most one running job or workflow in a group. | One job at a time in the group; jobs outside it still run. | One run proceeds; other stages using the resource are paused. |
| What happens to waiting work | By default a new pending run cancels the existing pending one; `queue: max` allows up to 100 pending runs and cannot be combined with `cancel-in-progress: true`. | Waiting jobs wait (`Waiting for resource`); the order is set by the process mode, default `unordered`, changeable only through the API. | `runLatest` (the default) lets only the latest run take the lock; `sequential` makes all runs take it in turn. |
| Cancelling superseded work | `cancel-in-progress: true` | `interruptible: true` with auto-cancel of redundant pipelines | Not covered here. |
| Where it is configured | In the workflow file | In `.gitlab-ci.yml`; process mode through the API | The check is set on the resource by its administrators, not in YAML; `lockBehavior` is in YAML |

Template 08's note that GitHub concurrency is not a FIFO queue describes the default single pending slot.
The `queue: max` option changes that, so a copy of template 08 should state which queue behaviour it relies
on. On Azure, `runLatest` drops older runs at the lock, which is the opposite of what an effect that must
not be skipped needs; choose `sequential` deliberately.

## Matrices, timeouts and retries

| Point | GitHub Actions | GitLab CI/CD | Azure Pipelines |
|---|---|---|---|
| Matrix | `strategy.matrix`, at most 256 jobs per run; `max-parallel` caps concurrency | `parallel:matrix`; limits **not established** from the pages read | `strategy.matrix` with named legs; `maxParallel` caps concurrency; `parallel` and `matrix` are mutually exclusive |
| Job timeout default | 360 minutes | **Not established** from the pages read | 60 minutes when not set; `0` means the maximum, which is 360 minutes on Microsoft-hosted agents for a public project |
| Retry | No job-level retry keyword; retries are written in the steps, as template 11 does | `retry` on a job, with `retry:when` to limit which failures retry; the maximum is **not established** from the pages read | `retryCountOnTaskFailure` on a task; limits not stated on the page read |
| Tolerating a failure | `continue-on-error` on a step or job | `allow_failure` | `continueOnError` on a job or step |

The catalog's retry rule (bounded, and only for failures classified as transient) maps most directly to
GitLab's `retry:when`. On GitHub and Azure the classification has to be written by hand, as template 11 does.

## Reuse, environments and merge ordering

| Point | GitHub Actions | GitLab CI/CD | Azure Pipelines |
|---|---|---|---|
| Reusable definitions | Reusable workflows called with `jobs.<id>.uses`; secrets must be passed again at each nesting level | `include` (evaluated first, then merged), `extends` | Templates (not covered on the pages read) |
| Protected targets | Environments; all deployment protection rules must pass before the job is sent to a runner | Protected environments and deployment approvals | Approvals and checks on environments and other resources, managed outside YAML; the approver list is fixed when checks start |
| Merge ordering | `merge_group` event for merge queues (template 06) | Merge trains (Premium and Ultimate): each pipeline runs on the merged result of the earlier requests; a failure drops that request and restarts the pipelines queued after it; at most 20 parallel pipelines by default | Not covered here |

## What this means for copying a template

- The gate logic in templates 03, 05 and 10 ports as logic, not as syntax. Re-express the condition and
  re-check its truth table, including skipped and cancelled inputs.
- Templates 07 and 08 depend on GitHub's concurrency semantics. On GitLab use a resource group and decide the
  process mode; on Azure use an exclusive lock and set `lockBehavior: sequential` for effects.
- Template 06 has no direct Azure equivalent in the pages read; GitLab merge trains need a paid tier.
- Pinned action references (`uses: owner/repo@sha`) are GitHub-specific; the equivalent supply-chain control
  on other providers is pinning included templates and container images.

## Sources

Read on 12 December 2026.

- GitHub, [Workflow syntax for GitHub Actions](https://docs.github.com/actions/using-workflows/workflow-syntax-for-github-actions)
  (needs, if, concurrency, environment, matrix limit, timeout-minutes)
- GitLab, [CI/CD YAML syntax reference](https://docs.gitlab.com/ci/yaml/) (stages, needs, allow_failure,
  interruptible, include, extends)
- GitLab, [Make jobs start earlier with needs](https://docs.gitlab.com/ci/yaml/needs/)
- GitLab, [Control how jobs run](https://docs.gitlab.com/ci/jobs/job_control/) (manual jobs and allow_failure)
- GitLab, [Resource group](https://docs.gitlab.com/ci/resource_groups/)
- GitLab, [Deployment safety](https://docs.gitlab.com/ci/environments/deployment_safety/)
- GitLab, [Merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains/)
- Microsoft, [Pipeline conditions](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/conditions?view=azure-devops)
- Microsoft, [Jobs in Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/phases?view=azure-devops)
- Microsoft, [Pipeline deployment approvals](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops)
- Microsoft, [steps.task definition](https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/steps-task?view=azure-pipelines)
