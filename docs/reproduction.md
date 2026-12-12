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
- `test_shadow_compare.py`, `test_intervals.py`, `test_input_binding.py`: as described in [proofs/README.md](../proofs/README.md).

Laboratories are checked against their retained JSON. Changing one expected disposition in a disposable copy makes `verify_local.py` fail.

## Workflow template checks

`proofs/check_workflows.py` checks each template in `workflows/` without contacting GitHub:

- YAML parses to a workflow with a name, trigger and jobs; the inactive header is present; no file is under `.github/workflows/`.
- Triggers are listed, and automatic triggers (`pull_request`, `merge_group`, `schedule`) are reported. `pull_request_target` and `workflow_run` are rejected.
- Top-level permissions are exactly `contents: read`; no job elevates them; no secret is referenced.
- Every external action is pinned to a 40-character commit; checkout does not persist credentials.
- Every job has a runner and `timeout-minutes`; `needs` refer to existing jobs and form no cycle; every expression refers to a declared job, output, step, matrix key or input; no expression is interpolated directly into a script.
- Shell steps pass `bash -n`. Each `python proofs/...` command, with matrix values or reusable inputs expanded, names an existing fixture and is executed locally; upstream job outputs are passed as environment values.
- Each aggregate gate (`if: always()`) is executed over every combination of upstream results (`success`, `failure`, `cancelled`, `skipped`, empty) and route values. It must admit at least one combination, never admit a failed, cancelled or missing obligation, and admit `skipped` only for a job that is itself conditional.
- Every template is listed in [workflows/README.md](../workflows/README.md).

Not checked locally: whether the pinned commits still match their upstream tags, hosted runner images and their default Python, merge queue and environment settings, concurrency replacement, artifact transport, and cross-platform behaviour. These are hosted semantics and stay `NOT_RUN` until a hosted run is recorded.

## Template qualification register

Status at `47837db` plus this change. "Local" means the static checks passed and every fixture command was executed locally. No template has a hosted run yet.

| Template | Starts automatically when installed | Local | Hosted | What a copier must replace or configure |
|---|---|---|---|---|
| 01 serial baseline | No | PASS | NOT_RUN | Replace the fixture command with the real full suite. |
| 02 parallel fan-out | No | PASS | NOT_RUN | Real independent checks; add a gate if a single required check is needed. |
| 03 required fan-in | No | PASS; gate admits 1 of 25 result combinations (all success) | NOT_RUN | Make `gate` the required status check in branch policy. |
| 04 bounded matrix | No | PASS (3 matrix values) | NOT_RUN | Matrix values and `max-parallel` for real suites. |
| 05 scoped routing | `pull_request` | PASS; gate admits 2 of 500 combinations; classifier walk-through below | NOT_RUN | Trusted classifier from the base branch, complete diff and real suites. |
| 06 merge queue | `pull_request`, `merge_group` | PASS | NOT_RUN | Configure merge queue and required checks. |
| 07 latest advisory | `pull_request` | PASS | NOT_RUN | Only for supersedable, effect-free checks. |
| 08 serialized effect | No | PASS | NOT_RUN | Real receiver idempotency; concurrency is not FIFO. |
| 09 reusable qualify | Only when called | PASS (input validated from 10) | NOT_RUN | Install with 10 under the same file name. |
| 10 reusable caller | No | PASS; gate admits 1 of 5 | NOT_RUN | Keep the reusable path in step with 09's file name. |
| 11 classified retry | No | PASS | NOT_RUN | Explicit, bounded transient classification. |
| 12 evidence reuse | No | PASS | NOT_RUN | Authenticated receipts and complete identity inputs. |
| 13 build once, promote | No | PASS; artifact walk-through below | NOT_RUN | Pin the digest outside the artifact (see below) and add a real promotion target. |
| 14 cross-platform | No | PASS on Linux only | NOT_RUN | Pin interpreter version; check each runner's actual toolchain. |
| 15 simulated rollback | No | PASS | NOT_RUN | Real state restoration and readback; staging and readback are independent fixture runs. |
| 16 agent budget admission | No | PASS | NOT_RUN | Atomic reservation and recheck at execution. |
| 17 authorization recheck | No | PASS | NOT_RUN | Receiver-side authority check bound to the effect. |
| 18 shadow migration | No | PASS (arm outputs passed to compare) | NOT_RUN | Authenticated observations from both arms. |
| 19 scheduled drift | `schedule` (default branch only) | PASS | NOT_RUN | Real evidence sources; audits never authorize effects. |
| 20 delivery vs deployment | No | PASS | NOT_RUN | Create `reference-staging` with required reviewers before use; an unconfigured environment has no protection. |
| 21 dependency closure | No | PASS | NOT_RUN | Real, complete dependency graph. |
| 22 economics batching | No | PASS | NOT_RUN | Measured costs. |
| 23 effect idempotency | No | PASS | NOT_RUN | Durable atomic storage. |
| 24 method evaluation | No | PASS | NOT_RUN | Real evaluation data. |
| 25 interval accounting | No | PASS | NOT_RUN | Real job interval records. |
| 26 input consumption binding | No | PASS | NOT_RUN | Real input capture and binding. |

All 26 use `contents: read`, no secrets and no deployment. None writes outside its own run. Every template calls a demonstration fixture; a copier must replace those commands with real checks before the workflow means anything.

### Walk-throughs outside the checker

These were run by hand on the recorded baseline; commands are reproducible in a disposable directory.

- **05 classifier.** In a scratch Git repository, the `classify` step returned `docs` for a docs-only change, `full` for a source change, `full` for empty SHAs, and `full` when the tested commit did not descend from the head.
- **13 artifact chain.** `sha256sum --check` accepted the intact artifact and rejected changed content. It also accepted changed content when the manifest was regenerated alongside it, because `SHA256SUMS` travels inside the same artifact. This matches the stated limitation ("relative to manifest, not signer or independent provenance"). A copier who needs integrity across jobs should publish the digest as a `build` job output and compare it in `qualify` and `promote`.

## Recording a run

Attach the receipt JSON to the issue, or paste its `head`, `python`, `summary` and any non-PASS rows. Keep failing and `NOT_RUN` results; do not rerun until green. A changed result is annotated next to the earlier one, not substituted for it.
