# Rights and licensing

The owner recorded these decisions on 14 December 2026 in [issue 23](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/23). The codes B1 to B6 refer to that issue's decision list.

MythologIQ Labs LLC is the copyright holder named in the [MIT License](LICENSES/MIT.txt), as the owner confirmed on 14 December 2026. The attribution below is a separate credit line.

## What is licensed, and how

| Material | Terms |
|---|---|
| The 93 executable source files listed in [`LICENSES/MIT-files.txt`](LICENSES/MIT-files.txt): the Python files in `proofs/`, the five labs in `manuscript/book/practice/labs/`, the figure builders in `manuscript/figures/`, and the 38 workflow templates in `workflows/` | [MIT License](LICENSES/MIT.txt) (B1) |
| The manuscript: the Markdown, figures and other material under [`manuscript/`](manuscript/) other than the listed Python files | All rights reserved (B2). The owner published the first edition on 16 December 2026 with all rights reserved; publication grants no license |
| Everything else, including recorded results and data (`proofs/results/`, lab expected outputs, figure data), JSON catalogs, rendered figures, `docs/`, `assets/` (other than the two decorative banner images below) and the repository's Markdown pages | All rights reserved; no license is granted |

Public visibility is not a license grant. A file is MIT licensed only if its path is in [`LICENSES/MIT-files.txt`](LICENSES/MIT-files.txt). A new file is not covered until the owner adds it to that list. Changes to a listed file are contributed under the license, as [contribution guidance](CONTRIBUTING.md) says, and still go through the third-party check below; the list itself is not a rights attestation. The figure-building code is MIT licensed; its input data and the figures it renders are not. When you copy a licensed file, include the [MIT License](LICENSES/MIT.txt) text with its copyright line, as the license requires. Workflow templates use constructed demonstration data and are not hardened for any particular production system.

External actions and packages that the code references, such as `actions/checkout` or PyYAML, keep their own licenses; this repository does not relicense them.

## Attribution

Credit the work as "Kevin Knapp, MythologIQ Labs LLC" (B3), with this acknowledgement of AI assistance:

> This work was developed under the author's direction with AI-assisted research, experimentation, software implementation, manuscript development, and technical review using ChatGPT, Claude, and Codex.
>
> The author directed the research objectives, methodological decisions, engineering principles, and editorial direction. AI-assisted contributions and experimental limitations are disclosed throughout the work.

## Third-party material

Third-party material is kept only once permission to redistribute it is verified; otherwise it is held out and removed or replaced (B5). A citation credits a source but does not give permission to redistribute it. Record the license of any third-party file before it is added.

The two decorative banner images in [`assets/`](assets/README.md), the repository header and the social card, follow the owner's decisions of 15 December 2026 in [issue 23](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/23) (B4, revised). They are kept as they are, without recording the tool that generated them, and no proprietary copyright or exclusive right is claimed in them; the all-rights-reserved statement does not apply to them. This does not place them in the public domain, grant anyone a license, or establish permission under the generating tool's terms, and they can be held out of a formal release if that is needed.

## Release formats

Releases of the manuscript, once authorized, are published as Markdown and PDF (B6).
