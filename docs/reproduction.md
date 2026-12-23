# Local reproduction and template qualification

This procedure reproduces every executable claim in the reference collection on one machine, offline, without credentials, network effects or hosted CI. It is the R03 verification contract ([#8](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/8)). A pass is local constructed-fixture verification. It is not hosted GitHub Actions qualification, a reproduction of the private historical research, or a production guarantee.

## Requirements

- CPython 3.10 or later. Recorded receipts used CPython 3.13.
- `git`, `bash` and `sha256sum` on `PATH` (only for source identities, gate checks and the artifact walk-through).
- PyYAML, optional, for the workflow template check. Without it that check reports `NOT_RUN` and the rest still runs. Nothing else is installed.

## One command

From the repository root:

```sh
python proofs/verify_local.py > receipt.json
```

The receipt lists every check in normal and optimized (`-O`) mode, the exact `HEAD`, the interpreter, and the Git blob of every source and expected-output file it relied on. Exit status 0 means every executed check passed; `NOT_RUN` is reported separately and never counts as a pass. It takes under a minute on a laptop.

| Check | Command it runs (both modes) | Oracle |
|---|---|---|
| Constructed patterns | `python proofs/patterns.py all` | Internal positive and negative controls, plus [retained output](../proofs/results/patterns.json) |
| Input consumption binding | `python proofs/input_binding.py` | [Retained output](../proofs/results/input-binding.json) |
| Proof regression suites | `python -m unittest discover -s proofs -p 'test_*.py'` | Each suite's own oracle and planted defects |
| Five laboratories | `python <lab>_lab.py` in `manuscript/book/practice/labs/` | Internal controls, plus semantic equality with `<lab>_lab_expected.json` |
| Workflow templates | `python proofs/check_workflows.py` | Static rules and local fixture execution, below |

Individual commands remain documented in [proofs/README.md](../proofs/README.md) and each laboratory page.

## What detects a wrong result

A passing run is only informative if a wrong implementation fails. The suites include these planted defects, each required to fail in both modes:

- `test_patterns.py`: thirteen monkeypatched faults (one per pattern) and six source-level defects applied to a disposable copy: retry budget overrun, retry count ignoring history length, disabled batch input guard, single-unit admission rejected, wrong reported closure size, permissive policy transfer.
- `test_check_workflows.py`: eighteen template defects, including malformed YAML, a missing inactive header, an unpinned action, write permission, a privileged trigger, a secret reference, direct expression interpolation into a script, a gate that admits a failed or ignored obligation, persisted checkout credentials, a missing timeout, a shell syntax error, an unknown pattern, a template placed under `.github/workflows/`, and an unlisted template.
- `test_pipeline_retries.py`: eighteen hand-derived pipeline cells, invariants over all 70 rows, a check that serial and parallel routes reach the same outcome and effects, and planted unsafe aggregation (pass on any job, count unfinished jobs as passed), unsafe retry (retrying assertions, ignoring the idempotency key) and an over-capacity pool.
- `test_receiver_authority.py`: fifteen hand-derived cases delivered to a producer-only and a revalidating receiver, judged by read-only readback of the receiver's effects (expired, stale and ABA policy, swapped target, revocation between decision and effect, replay, identical retry, conflicting payload, unknown issuer, malformed fields, an audit failure that rolls the effect back, a principal label with no approval); planted defects for receiver bypass, policy compared by text, no nonce store, an unknown issuer that fails open, a conflicting payload that overwrites and a decision reported as the effect.
- `test_mechanism_comparison.py`: nine changes applied to a constructed package with every test run for real, hand-derived suite failures and per-mechanism selections for six mechanisms, the registered costs, winner and break-even trace factor; planted evaluator defects for an oracle taken from the incumbent, NOT_ASSESSED comparators scored as zero, ranking by cost alone and ignoring trace overhead.
- `test_end_to_end.py`: four hand-derived scenarios carried from build to deployment readback (a passing refactor, a failed test, an incompatible interface refused before deployment, a truncated copy detected by readback and rolled back), checks that the build is reproducible and that tests run against the built artifact; planted defects for trusting the copy step's exit status, deploying after a failed test, skipping the interface check and not rolling back.
- `test_artifact_trust.py`: twelve hand-derived evidence cases under four consumer policies with their miss and false-positive totals, the M4 reason for each rejection, a registration error recorded rather than fitted, and a valid release that fails its functional check; planted policy defects for no expiry check, builder matched by prefix, missing evidence passed, unknown predicate passed and subject matched by name.
- `test_lifecycle_economics.py`: seven cost-model scenarios worked by hand and checked against an independent count over enumerated changes, the issue 8 hosted run's per-label job-seconds recomputed from a field-limited extract, 24 recomputed Chapter 8 claims and the committed sensitivity sweep; planted defects for maintenance counted twice, a per-attempt denominator, dropped holds, ranking an ineligible strategy, unobserved maintenance counted as zero, envelope reported as aggregate and rounding before summing.
- `test_deployment_recovery.py`: nine hand-derived deployment and recovery cases checked by independent readback of route, schema, row count, sum and integrity; planted defects for certifying from exit status, a health gate that counts only candidate errors, recovery judged by route alone, missing observations counted as zero and a rollout without an integrity readback.
- `test_provenance_equivalence.py`: fifteen pre-registered case dispositions across native and zipapp subjects, with NOT_RUN for any toolchain, interpreter or platform not present; planted defects for a gate that skips semantics, a provenance check that trusts the label without rebuilding, a consumer that ignores the interface version and a gate that promotes NOT_RUN, plus a check that a truncated archive is still rejected at semantics with the identity check off.
- `test_admission_queues.py`: ten hand-derived queue cells and a fifteen-step durable admission roster, including a real subprocess crash mid-write and a refused open on a corrupt middle record; planted defects for an off-by-one bound, a cancellation that keeps the worker, a FIFO pick that skips the head, accounting that drops withdrawals, a store that ignores idempotency keys, one that keeps a torn tail and one that opens past corruption.
- `test_cadence_treatments.py`: eight hand-derived oracle cells and the chapter's clean batching arithmetic, obligation and conservation checks over all 30 cells, and four planted scheduler defects (admitting a failed batch, keeping a result after its prefix changed, admitting a superseded revision, dropping a held change), plus a check that the completion-time prefix guard still holds when the hold's own invalidation is switched off.
- `test_detector_overlap.py`: the pre-registered portfolio table, fault roster and removal counts, plus a gate that treats a missing outcome as a pass, a gate that treats a detector error as a pass, an inclusive upper bound and a rounding-up reference.
- `test_snapshot_coherence.py`: the pre-registered 9-schedule by 4-mechanism table and totals, an M2 that compares the first observation with itself, an M4 that ignores its write journal, and an oracle that accepts any output. Removing M3's digest check is **not** detected by the registered schedules; an exploratory schedule added afterwards detects it.
- `test_shadow_compare.py`, `test_intervals.py`, `test_input_binding.py`: as described in [proofs/README.md](../proofs/README.md).
- `test_bounded_fuzzing.py`: four fuzz targets judged against a parser and two faulty copies of it. The suite requires the sound target to qualify and three defective targets to be refused (no check on the answer, every error swallowed, every input misframed), the `replay` and `search` commands to exit 1 on a faulty parser, a search that accepts nothing to fail, the log to hold only the kind and size of a finding, and each kept input to fail on the fault it came from.

Laboratories are checked against their retained JSON. Changing one expected disposition in a disposable copy makes `verify_local.py` fail.

## Workflow template checks

`proofs/check_workflows.py` checks each template in `workflows/` without contacting GitHub:

- YAML parses to a workflow with a name, trigger and jobs; the inactive header is present; no file is under `.github/workflows/`.
- Triggers are listed, and automatic triggers (`pull_request`, `merge_group`, `schedule`) are reported. `pull_request_target` and `workflow_run` are rejected.
- Top-level permissions are exactly `contents: read`; no job elevates them; no secret is referenced.
- Every external action is pinned to a 40-character commit; checkout does not persist credentials.
- Every job has a runner and `timeout-minutes`; `needs` refer to existing jobs and form no cycle; every expression refers to a declared job, output, step, matrix key or input; no expression is interpolated directly into a script.
- Shell steps pass `bash -n`. Each `python proofs/...` command names an existing fixture, and its arguments must be literals or `$VAR` references; any other syntax is reported as NOT_RUN. A step that calls a fixture is executed whole, as GitHub's default `bash -eo pipefail` shell would run it, from the repository root with `python` bound to the checking interpreter and its `-O` setting, so pipes, exit codes and `$GITHUB_OUTPUT` writes count. Its `env` is resolved through the step, job and workflow mappings to a literal, the value of the current matrix job (each matrix job is one assignment of every list-valued matrix key, shared by all of the step's variables; `include`, `exclude` or a non-list value is NOT_RUN), the caller's `with` input, or an upstream job output; a reusable workflow's fixtures run from its caller's check with the caller's inputs, and are NOT_RUN when the reusable file is checked alone. Upstream job outputs reach later steps only through the declared chain: what the step wrote to `$GITHUB_OUTPUT`, then the job's `outputs` entry. A binding or link the checker cannot resolve is reported as NOT_RUN and fails the check. A fixture step with its own `if` is not executed and is reported as NOT_RUN, because the checker does not evaluate step conditions. Jobs and steps are entered as GitHub would enter them: a fixture step that follows a step the checker does not execute, or sits in a job whose condition the checker cannot evaluate, is NOT_RUN and fails the check, a job that needs a failed or skipped job is not run, and a job that needs a job whose success depends on a step the checker does not execute is listed as unsettled and its fixtures are NOT_RUN, because GitHub runs it only if that job succeeds. The same holds for a reusable call: a calling job that is not run, or is unsettled, does not execute the callee's fixtures, which are NOT_RUN, and the callee is still checked under the caller's inputs. The one job condition evaluated is a comparison of an upstream job output with a literal: when that output was resolved locally the condition decides whether the job runs, comparing without regard to case as GitHub compares strings (a comparison of non-ASCII text runs as one branch), and otherwise the job runs as one branch and is listed as such. Template 05's routed jobs are NOT_RUN locally, because its classifier is a step the checker does not execute; its hosted run exercises them. A fixture step whose step, job or workflow sets a `working-directory` other than the repository root, or a `shell` other than `bash`, is NOT_RUN, because the checker runs it only from the root with bash. Every problem a reusable workflow has under its caller's inputs is also a problem of the caller.
- Jobs are checked in `needs` order, not file order. Each aggregate gate (`if: always()`) has its run steps executed in order over every combination of upstream results (`success`, `failure`, `cancelled`, `skipped`, empty) and route values; a combination is admitted only if every step succeeds or has `continue-on-error: true`; any other step `continue-on-error` value, or the setting on the gate job itself, is NOT_RUN. A job is a gate when its `if` is `always()`, written with or without `${{ }}`; any other status function in a job `if`, a job `if` written without `${{ }}`, or an `if` on a gate step is NOT_RUN. It must admit at least one combination, never admit a failed, cancelled or missing obligation, and admit `skipped` only for a job that is itself conditional. A gate with no run step, or whose run step, job or workflow sets a `working-directory` other than the repository root or a `shell` other than `bash`, is NOT_RUN, because the truth table runs gate scripts only from the root with bash.
- Every template is listed in [workflows/README.md](../workflows/README.md).

Not checked locally: whether the pinned commits still match their upstream tags, hosted runner images and their default Python, merge queue and environment settings, concurrency replacement, artifact transport, and cross-platform behaviour. These are hosted semantics; the register below records which were observed in the hosted run.

## Template qualification register

Status at `47837db` plus this change. "Local" means the static checks passed and every fixture command was executed locally. "Hosted" records one run on 2026-12-12 of the committed template, with only an added `pull_request` trigger, on GitHub-hosted runners (receipt on issue #8, harness PR #29, closed unmerged). PASS means every job reached the conclusion registered in advance; it is one observation on that day's runner images. Templates 27 to 38 were added after that run; their hosted status comes from the later catalog run of candidate `5a41102` on 2026-12-14, recorded with its file hashes in [catalog qualification](catalog-qualification.md), which shows any template edited since as STALE. Template 39 was added on 23 December 2026 and has no hosted run and no recorded actionlint result.

| Template | Starts automatically when installed | Local | Hosted | What a copier must replace or configure |
|---|---|---|---|---|
| 01 serial baseline | No | PASS | PASS | Replace the fixture command with the real full suite. |
| 02 parallel fan-out | No | PASS | PASS | Real independent checks; add a gate if a single required check is needed. |
| 03 required fan-in | No | PASS; gate admits 1 of 25 result combinations (all success) | PASS; a planted failing dependency failed `gate` | Make `gate` the required status check in branch policy. |
| 04 bounded matrix | No | PASS (3 matrix values) | PASS | Matrix values and `max-parallel` for real suites. |
| 05 scoped routing | `pull_request` | PASS; gate admits 2 of 500 combinations; classifier walk-through below | PASS (route `full`, `docs` skipped, gate success) | Trusted classifier from the base branch, complete diff and real suites. |
| 06 merge queue | `pull_request`, `merge_group` | PASS | PASS on `pull_request`; `merge_group` NOT_RUN | Configure merge queue and required checks. |
| 07 latest advisory | `pull_request` | PASS | PASS; concurrency replacement NOT_RUN | Only for supersedable, effect-free checks. |
| 08 serialized effect | No | PASS | PASS | Real receiver idempotency; concurrency is not FIFO. |
| 09 reusable qualify | Only when called | PASS when called from 10 (fixture run with `pattern: assurance`); NOT_RUN alone | PASS (called from 10) | Install with 10 under the same file name. |
| 10 reusable caller | No | PASS; gate admits 1 of 5 | PASS; a misspelled pattern failed the call and `gate` | Keep the reusable path in step with 09's file name. |
| 11 classified retry | No | PASS | PASS | Explicit, bounded transient classification. |
| 12 evidence reuse | No | PASS | PASS | Authenticated receipts and complete identity inputs. |
| 13 build once, promote | No | PASS; artifact walk-through below | PASS; changed artifact before the checksum stopped `qualify` and skipped `promote` | Pin the digest outside the artifact (see below) and add a real promotion target. |
| 14 cross-platform | No | PASS on Linux only | PASS on ubuntu, macOS and Windows runners | Pin interpreter version; check each runner's actual toolchain. |
| 15 simulated rollback | No | PASS | PASS | Real state restoration and readback; staging and readback are independent fixture runs. |
| 16 agent budget admission | No | PASS | PASS | Atomic reservation and recheck at execution. |
| 17 authorization recheck | No | PASS | PASS | Receiver-side authority check bound to the effect. |
| 18 shadow migration | No | PASS (arm outputs passed to compare) | PASS | Authenticated observations from both arms. |
| 19 scheduled drift | `schedule` (default branch only) | PASS | PASS on `pull_request`; `schedule` NOT_RUN | Real evidence sources; audits never authorize effects. |
| 20 delivery vs deployment | No | PASS | PASS on 2026-12-14 (separate run of candidate `2aca9ae` after the owner allowed the `reference-staging` environment; `deployment` bound to it) | Create `reference-staging` with required reviewers before use; an unconfigured environment has no protection. A run also records a deployment and its status objects in the repository's deployment history; the mapping form with `deployment: false` suppresses them but cannot be used with custom deployment protection rules. |
| 21 dependency closure | No | PASS | PASS | Real, complete dependency graph. |
| 22 economics batching | No | PASS | PASS | Measured costs. |
| 23 effect idempotency | No | PASS | PASS | Durable atomic storage. |
| 24 method evaluation | No | PASS | PASS | Real evaluation data. |
| 25 interval accounting | No | PASS | PASS | Real job interval records. |
| 26 input consumption binding | No | PASS | PASS | Real input capture and binding. |
| 27 snapshot coherence | No | PASS | PASS on 2026-12-14 (catalog run) | Real multi-file capture with a generation manifest written by the producer. |
| 28 detector overlap | No | PASS | PASS on 2026-12-14 (catalog run) | Real detectors, a fault roster for the product and an oracle independent of the producer. |
| 29 cadence treatments | No | PASS | PASS on 2026-12-14 (catalog run) | Measured setup and run costs; the provider's own merge queue behaviour (grouping, `merge_group`, required checks, cancellation, ejection). |
| 30 admission queues | No | PASS | PASS on 2026-12-14 (catalog run) | Storage durability and concurrent writers for a real admission service; measured service times and deadlines. |
| 31 pipeline retries | No | PASS | PASS on 2026-12-14 (catalog run) | The real pipeline's failure classification and its destination's idempotency; a provider's own retry and re-run semantics. |
| 32 provenance equivalence | No | PASS | PASS on 2026-12-14 (catalog run) | Other operating systems and architectures; a real signed attestation and a builder outside the job that produces the artifact. |
| 33 deployment recovery | No | PASS | PASS on 2026-12-14 (catalog run) | A real deployment target, its routing and its database; readback through the platform's own interfaces; measured recovery time. |
| 34 lifecycle economics | No | PASS | PASS on 2026-12-14 (catalog run) | Measured costs and hit rates; the account's own billing contract and invoices; complete interval records for the workload being priced. |
| 35 receiver authority | No | PASS | PASS on 2026-12-14 (catalog run) | An authenticated issuer registry and revocation source at the real receiver; readback of the actual effect through the receiver's own interface. |
| 36 mechanism comparison | No | PASS | PASS on 2026-12-14 (catalog run) | The project's own change history, fault roster and measured run costs; native path filters and any hosted test-impact service, which were NOT_ASSESSED. |
| 37 end-to-end | No | PASS | PASS on 2026-12-14 (catalog run) | A real deployment target with its own readback; an artifact registry and promotion between environments. |
| 38 artifact trust | No | PASS | PASS on 2026-12-14 (catalog run) | Public-key signing with real key management and a transparency log; a builder outside the job that produces the artifact; the provider's own attestation and verification tooling. |
| 39 bounded fuzzing | `pull_request`, `schedule` (default branch only) | PASS for the qualification, tests and replay; the 300-second search step and its event condition are not executed by the checker | NOT_RUN: added after the catalog run | A target for each entry point that reads outside data, a maintained fuzzing engine with per-input limits, and private storage for inputs that expose a fault. |

All 39 use `contents: read` and no secrets. None deploys anything outside GitHub or writes outside its own run, with one exception: template 20's `environment:` key makes GitHub create `reference-staging` if it does not exist and record a deployment with its status objects in this repository's deployment history. The hosted run of template 20 did exactly that here: `reference-staging` now exists in this repository with no secrets, variables or protection rules, and its deployment history holds one record for the temporary harness branch. Every template calls a demonstration fixture; a copier must replace those commands with real checks before the workflow means anything.

### Walk-throughs outside the checker

These were run by hand on the recorded baseline; commands are reproducible in a disposable directory.

- **05 classifier.** In a scratch Git repository, the `classify` step returned `docs` for a docs-only change, `full` for a source change, `full` for empty SHAs, and `full` when the tested commit did not descend from the head.
- **13 artifact chain.** `sha256sum --check` accepted the intact artifact and rejected changed content. It also accepted changed content when the manifest was regenerated alongside it, because `SHA256SUMS` travels inside the same artifact. This matches the stated limitation ("relative to manifest, not signer or independent provenance"). A copier who needs integrity across jobs should publish the digest as a `build` job output and compare it in `qualify` and `promote`.

## Catalog qualification

`python proofs/catalog.py --check` checks [workflows/catalog.json](../workflows/catalog.json), the registry that states each template's claim, the jobs its gate requires, whether it is effect-shaped, related templates and its hosted plan:

- Every template has exactly one registry entry and every entry has a template; no template is installed under `.github/workflows/`.
- Each required job, related template and hosted expectation names a real job or file; an effect-shaped template does not cancel in-progress runs; a job that binds an environment is registered as effect-shaped; a template excluded from hosted runs records why; a template with no local fixture must have a hosted run.
- Relative links in the catalog README, the qualification matrix and the provider guide resolve.
- Hosted receipts in `proofs/results/hosted-catalog.json` are bound to each template's git blob id. Each receipt also records the blob of every repository file the template's steps execute or read, found by following the files its `run` steps name, the modules they import and the proofs files they name. A template edited after its run is STALE, and so is a caller whose local reusable workflow was edited and a template whose executed file was edited or removed, one with no receipt is NOT_RUN, and only a receipt in which every run reports every job the template defines (each matrix leg, and the callee jobs of a reusable call) with its registered conclusion is PASS; one failed run is not hidden by a later passing one.
- [docs/catalog-qualification.md](catalog-qualification.md) is rendered from these inputs; `--check` fails when it is out of date and `--write` regenerates it.

The register above records the issue #8 hosted run at its candidate. The catalog matrix records hosted status against the templates' current bytes, and [provider portability](provider-portability.md) compares the mechanisms with GitLab CI/CD and Azure Pipelines.

## Recording a run

Attach the receipt JSON to the issue, or paste its `head`, `python`, `summary` and any non-PASS rows. Keep failing and `NOT_RUN` results; do not rerun until green. A changed result is annotated next to the earlier one, not substituted for it.
