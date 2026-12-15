# Governance decisions

The canonical Qortara Logic initialization kit was prepared for this repository with eight owner decisions open. The owner decided all eight on 14 December 2026 in [issue 7](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/7). This table records where each decision now lives; it is not a native external-lock audit record.

| Code | Owner decision | Decision | Recorded in |
|---|---|---|---|
| A1 | Accountable governance owner, maintainer and contributor roster | Kevin Knapp is the sole owner and maintainer | [GOVERNANCE.md](../GOVERNANCE.md), [MAINTAINERS.md](../MAINTAINERS.md) |
| A2 | Review and approval process | A clean Codex review at the exact head lets the authoring agent merge ordinary changes; the owner merges governance, security, rights and publication changes | [GOVERNANCE.md](../GOVERNANCE.md) |
| A3 | Governance amendments and exception authority | The owner only | [GOVERNANCE.md](../GOVERNANCE.md) |
| A4 | Confidential vulnerability reporting channel | GitHub private vulnerability reporting; turning it on and reading the setting back are still outstanding | [SECURITY.md](../SECURITY.md) |
| A5 | Security response owner and disclosure process | The owner; targets of 7 days to acknowledge and 90 days to coordinated disclosure, adjusted for severity | [SECURITY.md](../SECURITY.md) |
| A6 | Supported versions and security-fix policy | `main` only; no releases | [SECURITY.md](../SECURITY.md) |
| A7 | Architecture owner and decision acceptance | The owner accepts architecture decisions | [Architecture owner register](README.md) |
| A8 | Agent authority | Claude, Codex and ChatGPT act through the owner's GitHub account within bounded permissions, with no authority of their own; a clean Codex review counts as the independent review for ordinary changes | [GOVERNANCE.md](../GOVERNANCE.md), [Architecture owner register](README.md) |

Still open:

| Owner action | Status |
|---|---|
| Turn on GitHub private vulnerability reporting and confirm the setting by read-back (A4) | Outstanding |
| Authenticated agent-principal and host bindings | NOT_ESTABLISHED. A8 sets what agents may do through the owner's account; it does not verify an agent's identity. Principal-dependent operations under [AGENTS.md](../AGENTS.md) still report AGENT_PRINCIPAL_NOT_ESTABLISHED. |
| Independent technical and editorial acceptance review for publication, by a qualified human or a separate agent review (owner decision of 15 December 2026) | Not yet performed ([issue 25](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/25)) |
| Owner acceptance of the proposed reference collection architecture | Proposed |

The canonical native repository checks have not been executed. Hosted document generation and structural validation do not establish runtime enforcement. Do not manually fabricate journal entries. The journals are initialized empty and require authorized runtime-backed evidence; public journal content must be screened for disclosure before any write.
