# Repository governance

The owner recorded these decisions on 14 December 2026 in [issue 7](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/7). The codes A1 to A8 refer to that issue's decision list.

## Roles
Kevin Knapp (GitHub `Knapp-Kevin`) is the sole accountable owner and maintainer (A1). [MAINTAINERS.md](MAINTAINERS.md) lists the roles; the roster records decisions and grants no permission by itself.

AI assistants (Claude, Codex and ChatGPT) act through the owner's GitHub account within bounded permissions and hold no authority of their own (A8). Authenticated agent-principal and host bindings remain NOT_ESTABLISHED; see the [architecture owner register](docs/README.md). A commit, comment or review posted under that account by an assistant is the assistant's work, not the owner's approval.

## Decisions
Ordinary changes: when Codex's automated review of the exact head commit completes with no unresolved findings, the agent that authored the pull request may merge it (A2). A clean Codex review counts as the independent review for ordinary changes (A8). It is an owner-approved review mechanism, not proof of an authenticated independent principal and not a substitute for the publication acceptance review below. Local checks must pass at that head, and no failing check may be bypassed.

Publication acceptance (owner decision of 15 December 2026, [issue 25](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/25)): independent technical, editorial, accessibility and disclosure acceptance may be given by a qualified human or by a separate agent review, such as a Claude Code review run apart from the implementation. That review covers an identified exact candidate and records its scope, evidence, findings, limitations and disposition. A routine clean code-review result is not that review. An agent review is not human peer review, does not establish an authenticated independent principal, and reports human usability it could not test as untested. The evidence standard and the owner's release authorization are unchanged.

Owner-merged changes: the owner merges any change to governance, security, rights or publication files (A2). These are `GOVERNANCE.md`, `MAINTAINERS.md`, `SECURITY.md`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, the license and rights files, [docs/README.md](docs/README.md), [docs/governance-open-items.md](docs/governance-open-items.md), [docs/evidence-policy.md](docs/evidence-policy.md), anything under `.qortara/`, and any change that releases or publishes the manuscript.

The owner accepts architecture decisions (A7). A proposed architecture document stays proposed until the owner accepts it.

## Amendments
Only the owner may amend governance policy or grant an exception to it (A3). An exception is recorded in the pull request or issue that uses it.

## Public disclosure boundary

Only anonymized, disclosure-cleared manuscript material may be transferred into this public repository. This applies to branches, draft pull requests, commit history, figures, metadata, source examples, logs, and release artifacts, not merely the default branch.

Keep identifiable research, subject mappings, original evidence and internal review records outside this repository. Do not transfer an unqualified manuscript for review here. Constructed teaching examples must be clearly distinguished from historical observations; do not invent or alter measurements to conceal identity.

A direct-identifier scan is necessary but insufficient. Before any additional manuscript transfer, require review of indirect identification risk, rights, technical fidelity, and the exact candidate inventory. Unresolved disclosure risk blocks the affected transfer. Final publication also requires explicit owner authorization and the applicable technical and editorial reviews.

This disclosure rule does not establish a reviewer identity, grant merge authority, or waive any repository-specific approval or security policy. The [evidence policy](docs/evidence-policy.md) and [open governance decisions](docs/governance-open-items.md) remain applicable.
