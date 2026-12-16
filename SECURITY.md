# Security policy

The owner recorded these decisions on 14 December 2026 in [issue 7](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/7) (A4 to A6).

## Reporting vulnerabilities
The owner decided to use GitHub's private vulnerability reporting (A4): open this repository's **Security** tab and choose **Report a vulnerability**. The setting is on: a read-back of the repository settings on 15 December 2026 returned private vulnerability reporting as enabled. If the **Report a vulnerability** button is not shown, open an issue that asks the owner for a private contact channel, and put no vulnerability details in it.
Do not publish sensitive vulnerability details in an issue, pull request or discussion.

## Response
The owner, Kevin Knapp, is the security response owner (A5). The targets are acknowledgement within 7 days and coordinated disclosure within 90 days, both adjusted for severity.

## Supported versions
Only the `main` branch is supported (A6). The first tagged edition of the book, v1.0.0, was published on 16 December 2026. A tag marks an edition of the text and gets no separate security support. Security fixes land on `main`.

The workflow templates in `workflows/` are teaching examples. They are inactive in this repository, use constructed demonstration data, and are not hardened for any particular production system. Review a template's permissions and pinned actions before copying it.
