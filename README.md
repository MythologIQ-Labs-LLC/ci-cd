# CI/CD Engineering

> **Published edition, 23 December 2026.** All rights reserved; see [RIGHTS.md](RIGHTS.md). The assembled [Markdown](manuscript/build/engineering-trustworthy-software-delivery.md) and [PDF](manuscript/build/engineering-trustworthy-software-delivery.pdf) are built from the same 41 source files; their hashes and checks are in the [build receipt](manuscript/build/README.md). The first edition, v1.0.0 of 16 December 2026, was accepted by separate agent review, not human peer review; its publication records are in [issue #26](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/26). That review did not cover the fuzzing section added to Chapter 1 since.

![CI/CD Engineering: practical workflow patterns for change, qualification, delivery, recovery and evidence](assets/ci-cd-engineering-readme-banner.jpg)

[![Manuscript: published edition](assets/manuscript.svg)](manuscript/book/README.md) [![Workflows: inactive examples](assets/templates.svg)](workflows/README.md) [![Rights: MIT code, text reserved](assets/rights.svg)](RIGHTS.md)

Software delivery should make changes safer and faster, not just turn checks green. As AI-assisted coding increases the rate of proposed changes, verification, review and deployment capacity can become the real bottlenecks.

This repository brings together **Engineering Trustworthy Software Delivery**, a textbook by Kevin Knapp, and a growing collection of individual CI/CD workflow examples and executable constructed demonstrations. Learn a decision principle, inspect its workflow shape, and test a bounded example before adapting it to your own system.

The goal is a practical reference for both conventional and agentic development. The collection is not a turnkey production pipeline or a claim of universal best practice, and the book has not been peer reviewed.

## Contents

- [Start here](#start-here)
- [Read the book](#read-the-book)
- [Workflow patterns](#workflow-patterns)
- [Evidence and verification](#evidence-and-verification)
- [Repository structure](#repository-structure)
- [Governance](#governance)
- [Status, contribution and rights](#status-contribution-and-rights)

## Start here

**Read:** open the [book contents](manuscript/book/README.md) and start with Chapter 1, read the whole book in [one file](manuscript/build/engineering-trustworthy-software-delivery.md) or as a [PDF](manuscript/build/engineering-trustworthy-software-delivery.pdf) (see the [build receipt](manuscript/build/README.md)), or use the [workflow catalog](workflows/README.md) to select a pattern by decision problem.

**Try:** with Python 3.10+ installed, run this from a checkout of the repository:

```sh
python proofs/patterns.py assurance
```

Expected output:

```json
{
  "assurance": {
    "admit_complete": true,
    "deny_incomplete": true
  }
}
```

The example rejects failed, skipped, cancelled and missing obligations even when another check passes. It is a local constructed demonstration and makes no network calls or external changes. Run `python proofs/patterns.py all` to check the other included scenarios. See the [proof scope and limits](proofs/README.md).

## Read the book

The [book](manuscript/book/README.md) includes ten chapters, worked solutions, a continuous fictional case, five offline laboratories, glossary, notation, subject index and bibliography. The learning sequence moves from assurance economics through qualification, invalidation, agentic capacity, pipeline resilience, environment equivalence, product quality, portfolio economics and governance, ending with an author-side evaluation of an engineering control.

The book is a **published edition**, issued without its private historical corpus. It distinguishes theoretical arguments, reported observations, scholarly sources and constructed teaching fixtures. It is not independently certified anonymous or peer reviewed; its reported historical observations are not reproducible from this repository alone.

## Workflow patterns

The [catalog](workflows/README.md) contains individual YAML templates for serial and parallel qualification, stable fan-in gates, bounded matrices, selective routing, merge-group checks, cancellation, serialization, reusable workflows, retries, reuse, artifact promotion, platform transfer, recovery, budget admission, authorization, migration and method evaluation and interval accounting.

These files are intentionally stored outside `.github/workflows/`. **Nothing runs on GitHub merely because these files are present.** Copy and adapt only a selected pattern in a disposable repository after checking its prerequisites, event triggers, costs and permissions. The templates contain no deployment credentials or production effects. The [chapter coverage map](docs/coverage.md) identifies remaining implementation work rather than claiming exhaustive coverage.

## Evidence and verification

The local proof harness uses new synthetic data. Its assertions support the named fixture behavior, not the empirical findings of the private research corpus, a proof of production correctness, or actual hosted scheduling behavior. The [evidence policy](docs/evidence-policy.md) sets the standard for future reproducible experiments and provider-specific qualification. The five manuscript labs are separate instructional fixtures.

## Repository structure

| Location | Purpose |
|---|---|
| [`manuscript/book/`](manuscript/book/README.md) | Complete manuscript source and practice material |
| [`manuscript/figures/`](manuscript/figures/) | Manuscript figures |
| [`workflows/`](workflows/README.md) | Inactive individual GitHub Actions templates and decision guide |
| [`proofs/`](proofs/README.md) | Executable local constructed demonstrations |
| [`docs/`](docs/coverage.md) | Coverage map and evidence policy |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution and disclosure boundaries |
| [`RIGHTS.md`](RIGHTS.md) | What is MIT licensed, what is reserved, and attribution |

## Governance

Read the [repository governance](GOVERNANCE.md), [security policy](SECURITY.md) and [architecture index](ARCHITECTURE_INDEX.md) before making governed changes. The owner's governance decisions of 14 December 2026 are recorded in these files and listed in the [governance decisions](docs/governance-open-items.md) table. Their presence does not establish runtime enforcement; the native Qortara checks have not been run. The [maintainer roster](MAINTAINERS.md) records roles, including the publication acceptance review. Only anonymized, disclosure-cleared manuscript material may enter any public branch, commit or draft pull request; publication approval and rights clearance remain separate requirements.

## Status, contribution and rights

The book is a published edition (23 December 2026; the first edition is tagged v1.0.0, 16 December 2026); the workflow collection remains a working reference. The owner's publication decisions and the acceptance records are in [issue #26](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/26). To report an error, open an issue; corrections land on `main` and are issued as a later tagged edition. Workflow templates stay inactive here. Their hosted runs used standard GitHub-hosted runners in a temporary harness; the [catalog qualification](docs/catalog-qualification.md) gives each template's hosted status, including any template not run and the limits of what was qualified. The executable code and workflow templates are [MIT licensed](LICENSES/MIT.txt); the manuscript, results, figures, SVG artwork and all other material are all rights reserved. No proprietary rights are claimed in the two decorative banner images. [Rights and licensing](RIGHTS.md) gives the scope, attribution and third-party rules. Please review [contribution guidance](CONTRIBUTING.md) and the [evidence policy](docs/evidence-policy.md) before proposing changes. Repository artwork and the [social preview](assets/social-preview.jpg) are described in the [asset inventory](assets/README.md).
