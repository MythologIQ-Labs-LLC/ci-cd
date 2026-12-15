# End-to-end example: one change from build to deployment readback

## Who this is for

This page is the suggested next stop, after the introduction, for a reader who is new to CI/CD, or who wants to see the book's lifecycle vocabulary applied to something that runs. It walks one small program through five stages: build, test, release, deploy and read back. It then shows what happens when a test fails, when a release is incompatible with its target and when a deployment copy is damaged. Everything runs offline on one machine with Python's standard library, no credentials and no network.

The example is a constructed teaching fixture written by one author, not a replay of a studied project, and it adds no historical observation to any chapter. Its scenarios and expected outcomes were registered before the code was written; the pre-registration and result receipt are on [issue #19](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/19). The [foundations coverage map](foundations-coverage.md) shows where each topic it touches is treated in depth.

## Four words the book keeps apart

Many teams say "the pipeline passed" when they mean several different things. This book separates them, and the example gives each one a concrete stage and a concrete piece of evidence.

| Lifecycle step | What the example does | What counts as evidence here | The book's term | What this step does not establish |
|---|---|---|---|---|
| Build | Packs the program once into a single zip application with fixed timestamps and sorted entries; the tests are left out of it. | The artifact's SHA-256 digest. Building the same source twice gives the same digest. | Artifact identity and reproducibility, [Chapter 6, section 2](../chapters/06-execution-environment-equivalence.md#2-different-propositions-different-evidence) | That the artifact is correct. A reproducible build reproduces a wrong program just as faithfully. |
| Qualification | Runs the unit tests with the built artifact on the import path, not the source tree. | The tests' result against those exact bytes. | [Qualification](glossary.md#assurance-applicability-and-authority): obtaining and evaluating the evidence a transition needs | Compatibility with the place the artifact will run, or permission to release it. |
| Delivery | Asks the built artifact for its version and interface and writes a release record: version, interface and digest. | A release record that names exactly which bytes were qualified. | [Delivery boundary](glossary.md#delivery-execution-and-recovery): qualified scope legitimately admitted as a deliverable | That anything has been placed anywhere. |
| Deployment | Checks that the target accepts the release's interface, copies the artifact into the target's `releases/` directory and swaps a `current` pointer. | Only readback: running what the target now serves and checking its digest, version, interface and a probe result. | [Deployment](glossary.md#delivery-execution-and-recovery) is placement; [verified deployment](glossary.md#delivery-execution-and-recovery) adds operational verification | That users can complete a real task. One probe is not a user journey. |

Two of these mappings are narrower than the book's general terms, and it is worth knowing where.

- **Delivery.** The book's delivery boundary is qualified scope that is also *legitimately admitted*: someone or something with authority decides the deliverable may proceed. The example has no separate authority decision. A release record is written automatically once the tests pass, which is the shape of a fully automated pipeline. The admission rule is stipulated by the code, not exercised as a decision. [Chapter 9, section 3](../chapters/09-procedural-efficacy.md#3-separate-procedure-completion-from-engineering-effect) explains why procedure completion and permission are different things.
- **Verified deployment.** The example's readback compares the digest and version that the target serves with the release record. [Chapter 7's event table](../chapters/07-product-quality.md#2-define-the-intended-outcome-before-selecting-the-metric) treats that as evidence of placement. Readback also checks the interface and one probe calculation, which is a minimal operational check. The example labels a case that passes all of this "deployed and verified". In the book's terms that is a verified placement against one constructed probe, not evidence of a working user journey ([Chapter 7, section 4](../chapters/07-product-quality.md#4-a-passing-health-check-is-not-a-successful-user-journey)).

## The fixture

The program is a tiny pricing package. Its function `total(items)` returns the sum of quantity times unit price, in cents. Its command entry point prints the version, the interface number and the total for a list of items given on the command line. Its three unit tests check one total, an empty order and the interface number.

The deployment target is a temporary directory. A file named `current` holds the name of the release being served, and the releases live under `releases/`. Deploying means copying the artifact into `releases/` through a staging file and then replacing `current` in one rename. The target accepts interface 2 only.

Every scenario starts from a target that is already serving version 1.0, deployed by the same pipeline. Readback runs whatever `current` points at with the probe order `[[2, 150], [1, 99]]` and expects a total of 399, interface 2, and the version and digest named in the release record.

Each stage is judged by what can be read back, never by its own exit status. That rule is the point of the example: the copy step in this fixture always reports success, even when it has written a damaged file.

## Follow one change through

Case E1 is an ordinary refactor: version 1.1 computes the same total with the multiplication written the other way round.

1. **Build.** The source is packed into one zip application. The tests are not in it.
2. **Test.** The tests run against that zip file and pass.
3. **Release.** The pipeline runs the built artifact to read its version and interface, and records version 1.1, interface 2 and the artifact's digest.
4. **Deploy.** The interface is 2, so the target accepts it. The artifact is copied into `releases/` and `current` is switched to it.
5. **Readback.** The pipeline runs what the target now serves. The digest and version match the release record, the interface is 2 and the probe total is 399.

The recorded disposition is "deployed and verified", and the target serves version 1.1 afterwards.

## Four changes, four outcomes

The other three cases each plant one adverse condition. The table and the figure come from the retained [raw results](../../../proofs/results/end-to-end.json).

| Case | Change | Stages reached | Disposition | Target serves after |
|---|---|---|---|---|
| E1 | v1.1, a refactor | build, test, release, deploy, readback | deployed and verified | 1.1 |
| E2 | v1.1 with a pricing bug | build, test | rejected at test | 1.0 |
| E3 | v2.0, interface 3, tests updated | build, test, release, deploy | refused at deploy: interface not accepted | 1.0 |
| E4 | v1.1 with a truncated copy | build, test, release, deploy, readback, rollback, readback | deployment failed, rolled back | 1.0 |

![Four constructed changes. E1 passes all five stages and the target serves 1.1. E2 stops at test, E3 stops at the deploy precondition, and E4 fails its first readback, rolls back and reads back again; in those three cases the target still serves 1.0.](../../figures/00-end-to-end.svg)

*Constructed, local and disposable. Cells and labels are generated from the raw results by [fig_00_end_to_end.py](../../figures/fig_00_end_to_end.py).*

**E2: a defect caught by qualification.** The pricing bug adds quantity and price instead of multiplying them. The artifact builds cleanly and reproducibly; the tests against that artifact fail, and nothing further happens. The target never sees the change.

**E3: qualified, delivered, and still not deployable.** Version 2.0 changes its output field and declares interface 3. Its own tests were updated with it, so it passes qualification, and a release record is written. The deploy stage then compares the release's interface with the one the target accepts and refuses before copying anything. Passing your own tests says nothing about whether the place you are deploying to can use the result. That check belongs to deployment, and it has to happen before the target changes.

**E4: a deployment that reported success and was wrong.** The artifact is good, but the copy into the target is cut to half its length. The copy step reports success and the pointer swap completes. Readback runs the served file, finds that it does not run correctly, and fails. The pipeline then points `current` back at the previous release, runs it again and checks that it is the prior release and returns the probe total. Only then is the case recorded as "deployment failed, rolled back".

## Planted pipeline defects

The four cases show a correct pipeline. Four planted defects show what each stage's rule is protecting against. Each defect is selected on the command line; the [tests](../../../proofs/test_end_to_end.py) require each one to change a disposition, and the command exits with status 1 when any case deviates from the registered outcome. The retained raw results file holds the clean run only. The defect outcomes below are those asserted by the named tests and registered on the issue.

| Defect | What the pipeline gets wrong | Case affected | Disposition under the defect | Test |
|---|---|---|---|---|
| `trust_exit_status` | Believes the copy step's exit status and skips readback | E4 | "deployed and verified", while the target serves a file that does not run | `test_trust_exit_status_certifies_a_broken_target` |
| `deploy_on_test_failure` | Continues after failed tests | E2 | "deployment failed, rolled back": the bug reaches the target and is caught only by readback | `test_deploy_on_test_failure` |
| `skip_interface_check` | Deploys without checking the interface the target accepts | E3 | "deployment failed, rolled back": the target briefly serves an incompatible release | `test_skip_interface_check` |
| `no_rollback` | Detects the failure but does not restore the prior release | E4 | "deployment failed, not recovered": the target serves nothing that runs | `test_no_rollback_leaves_target_broken` |

The first defect is the false success that opens the book's [introduction](../front-matter/introduction.md#a-green-pipeline-that-delivered-nothing): a step reports success and the intended result is not there. Under it, E1 is also certified without readback; its disposition does not change only because nothing in E1 is broken.

## What the example establishes, and what it does not

It shows, in one constructed fixture, that the four steps produce four different pieces of evidence and fail in different ways. A reproducible build did not stop a pricing bug (E2). Passing tests did not make a release deployable (E3). A successful copy did not mean the target was serving the release (E4). In each case the target kept serving the previous version because a later stage did not trust an earlier one.

It does not establish anything about a real deployment platform. A directory and a pointer file stand in for an environment, so there is no network, service, load balancer, database, durable user data, configuration, exposure to users or concurrent deployment. The rollback here restores a pointer and re-reads one probe; [Chapter 7, section 8](../chapters/07-product-quality.md#8-rollback-is-a-mechanism-recovery-is-an-outcome) explains why restoring a version is not the same as recovering state, and [Laboratory 4](../practice/labs/recovery.md) exercises that difference separately. No timing, cost or failure frequency is measured or implied. One author wrote the fixture, the pipeline, the predictions and the test oracle. The oracle in the tests is written out by hand from the pre-registration rather than imported from the module, and the planted defects are the independent check that the tests can fail.

The book's historical material contains real cases with a similar shape, for example the release in [Chapter 7, section 1](../chapters/07-product-quality.md#1-the-release-that-passed-qualification-but-failed-to-reach-its-destination) whose qualification succeeded and whose staging deployment and readback failed. The example is not evidence about those cases and must not be pooled with them.

## Reproduce

From the repository root, with Python 3.10 or later:

```sh
python proofs/end_to_end.py > /tmp/end-to-end.json
cmp /tmp/end-to-end.json proofs/results/end-to-end.json
python -m unittest discover -s proofs -p test_end_to_end.py
python -O -m unittest discover -s proofs -p test_end_to_end.py
python proofs/end_to_end.py trust_exit_status    # exits 1: a case deviates from the registered outcome
python manuscript/figures/build_experiment_figures.py --check
```

On 14 December 2026, with CPython 3.13 on Linux x86-64, the fresh output was byte-identical to the retained results, the 18 tests passed in normal and optimized mode, each of the four defects exited with status 1, and the figure check reported the figure current. The repository's own check, `python proofs/verify_local.py`, compares a fresh run with the retained file as parsed JSON.

The [experiment](../../../proofs/end_to_end.py), its [tests](../../../proofs/test_end_to_end.py), the [raw results](../../../proofs/results/end-to-end.json) and the inactive [workflow template](../../../workflows/37-end-to-end.yml) are retained in the repository. The template runs the example and its tests on a standard hosted runner when started by hand. The [catalog qualification record](../../../docs/catalog-qualification.md) holds one hosted run of a copy of the template, differing only by an added `pull_request` trigger, which concluded successfully on 14 December 2026. That run shows the template executes on those runners on that date. It qualifies no provider deployment feature.

## Before copying the workflow template

The template is a teaching shape, not a deployment pipeline. Before adapting it:

- Replace the example program, its tests and the directory target with your real build, your real test suite and a real target. Keep the rule that tests run against the built artifact, not the source tree.
- Replace the release record with your artifact registry or release channel, and make sure the record names the exact bytes by digest.
- Replace the interface precondition with whatever compatibility contract your target actually enforces, and check it before the target changes.
- Replace readback with a read from the target's own interface: what it reports it is serving, plus at least one meaningful operational check. Decide what happens when readback cannot run at all.
- Give the job only the permissions it needs. The template has `contents: read` and no deployment credentials; a real deployment needs credentials, an environment with its own protection rules and an owner's authority to deploy, none of which the template provides.
- Decide what rollback must restore in your system, including configuration and data, and test that it does.

## Where to go next

| If the step that interests you is... | Read |
|---|---|
| Build and artifact identity | [Chapter 3, section 1](../chapters/03-change-propagation.md#1-the-identity-that-stayed-the-same) and [Chapter 6, section 6](../chapters/06-execution-environment-equivalence.md#6-reproducibility-compiler-diversity-and-cache-validity) |
| Qualification and what a test establishes | [Chapter 1](../chapters/01-assurance-opening.md#start-with-what-must-be-true) and [Chapter 2, section 2](../chapters/02-qualification-cadence.md#2-different-work-at-different-times) |
| Testing what is actually distributed | [Chapter 6, section 5](../chapters/06-execution-environment-equivalence.md#5-install-the-actual-distribution-and-test-the-actual-behavior) |
| Delivery, admission and authority | [Chapter 9, section 2](../chapters/09-procedural-efficacy.md#2-classify-the-obligation-before-choosing-the-mechanism) |
| Deployment, readback and user outcomes | [Chapter 7, sections 2 to 4](../chapters/07-product-quality.md#2-define-the-intended-outcome-before-selecting-the-metric) |
| False success from an exit status | [Chapter 1: When a green workflow is wrong](../chapters/01-assurance-opening.md#when-a-green-workflow-is-wrong) and [Chapter 7, section 5](../chapters/07-product-quality.md#5-distinguish-successful-refusal-deferral-and-false-success) |
| Rollback and recovery | [Chapter 7, section 8](../chapters/07-product-quality.md#8-rollback-is-a-mechanism-recovery-is-an-outcome), [Chapter 5, section 8](../chapters/05-pipeline-complexity.md#8-migration-and-rollback-preserve-effects-and-authority) and [Laboratory 4](../practice/labs/recovery.md) |

## Exercise: remove a stage

A colleague proposes two simplifications to this pipeline: drop the readback stage, because "the copy never fails", and drop the interface check, because "the tests already passed". Using the retained results and the two matching defects, say for each proposal which case changes, what disposition the pipeline would then record, and what the target would serve. Then say which stage of the four the removed check belongs to.

### Worked solution

**Dropping readback** is the `trust_exit_status` defect. In the retained clean run, E4 reaches seven stages, fails its first readback, rolls back, reads back again and records "deployment failed, rolled back", with the target serving 1.0. Under the defect E4 stops after deploy, records "deployed and verified" and leaves the target serving a file that does not run: `python proofs/end_to_end.py trust_exit_status` reports `null` as what E4's target serves afterwards, and `test_trust_exit_status_certifies_a_broken_target` requires exactly that. The copy step's exit status was success in both runs, so it cannot tell the two apart. Readback belongs to deployment: it is the only evidence in this example that the target is serving the release.

**Dropping the interface check** is the `skip_interface_check` defect. In the clean run E3 reaches four stages and records "refused at deploy: interface not accepted", and the target is never changed. Under the defect E3 is copied in and switched to, fails readback because it reports interface 3 and no `total` field, is rolled back and records "deployment failed, rolled back", as `test_skip_interface_check` requires. The target ends on 1.0 again, but only after briefly serving an incompatible release. Passing tests qualified E3's own behavior; they did not show that the target could use it. The check is a deployment precondition, and its value is that it acts before the target changes.

A good answer also notes what the exercise does not show: how often copies fail or interfaces change in practice, or how long a real target would serve the wrong release. Those depend on the real system.

[Foundations coverage map](foundations-coverage.md) · [Reader guide](../front-matter/reader-guide.md) · [Glossary](glossary.md) · [Contents](../README.md)
