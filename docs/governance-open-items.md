# Governance decisions

The canonical Qortara Logic initialization kit was prepared for this repository with eight owner decisions open. The owner decided all eight on 14 December 2026 in [issue 7](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/7). This table records where each decision now lives; it is not a native external-lock audit record.

| Code | Owner decision | Decision | Recorded in |
|---|---|---|---|
| A1 | Accountable governance owner, maintainer and contributor roster | Kevin Knapp is the sole owner and maintainer | [GOVERNANCE.md](../GOVERNANCE.md), [MAINTAINERS.md](../MAINTAINERS.md) |
| A2 | Review and approval process | A clean Codex review at the exact head lets the authoring agent merge ordinary changes; the owner merges governance, security, rights and publication changes | [GOVERNANCE.md](../GOVERNANCE.md) |
| A3 | Governance amendments and exception authority | The owner only | [GOVERNANCE.md](../GOVERNANCE.md) |
| A4 | Confidential vulnerability reporting channel | GitHub private vulnerability reporting | [SECURITY.md](../SECURITY.md) |
| A5 | Security response owner and disclosure process | The owner; acknowledge within 7 days; coordinated disclosure within 90 days | [SECURITY.md](../SECURITY.md) |
| A6 | Supported versions and security-fix policy | `main` only; no releases | [SECURITY.md](../SECURITY.md) |
| A7 | Architecture owner and decision acceptance | The owner accepts architecture decisions | [Architecture owner register](README.md) |
| A8 | Agent principals | Claude, Codex and ChatGPT act through the owner's GitHub account with no authority of their own; a clean Codex review counts as the independent review for ordinary changes | [GOVERNANCE.md](../GOVERNANCE.md), [Architecture owner register](README.md) |

Still open: a qualified human technical and editorial reviewer for publication ([issue 25](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/25)), and the owner's acceptance of the proposed reference collection architecture.

The canonical native repository checks have not been executed. Hosted document generation and structural validation do not establish runtime enforcement. Do not manually fabricate journal entries. The journals are initialized empty and require authorized runtime-backed evidence; public journal content must be screened for disclosure before any write.
