# Rights and licensing

The owner recorded these decisions on 14 December 2026 in [issue 23](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/23). The codes B1 to B6 refer to that issue's decision list.

## What is licensed, and how

| Material | Terms |
|---|---|
| Executable source files: the Python files (`*.py`) in [`proofs/`](proofs/), [`manuscript/book/practice/labs/`](manuscript/book/practice/labs/) and [`manuscript/figures/`](manuscript/figures/), and the workflow templates (`*.yml`) in [`workflows/`](workflows/) | [MIT License](LICENSES/MIT.txt) (B1) |
| The manuscript: the Markdown, figures and other material under [`manuscript/`](manuscript/) other than the Python files above | All rights reserved until the owner makes a publication decision (B2) |
| Everything else, including recorded results and data (`proofs/results/`, lab expected outputs, figure data), JSON catalogs, rendered figures, `docs/`, `assets/` and the repository's Markdown pages | All rights reserved; no license is granted |

Public visibility is not a license grant. A file is MIT licensed only if it falls in the first row. The figure-building code is MIT licensed; its input data and the figures it renders are not. When you copy a licensed file, include the [MIT License](LICENSES/MIT.txt) text with its copyright line, as the license requires. Workflow templates use constructed demonstration data and are not hardened for any particular production system.

External actions and packages that the code references, such as `actions/checkout` or PyYAML, keep their own licenses; this repository does not relicense them.

## Attribution

Credit the work as "Kevin Knapp, MythologIQ Labs LLC" (B3), with this acknowledgement of AI assistance:

> This work was developed under the author's direction with AI-assisted research, experimentation, software implementation, manuscript development, and technical review using ChatGPT, Claude, and Codex.
>
> The author directed the research objectives, methodological decisions, engineering principles, and editorial direction. AI-assisted contributions and experimental limitations are disclosed throughout the work.

## Third-party material

Third-party material without a verified license is held out of the repository, then replaced or cited properly (B5). Quote and cite sources rather than copying them, and record the license of any third-party file before it is added.

The two banner images in [`assets/`](assets/README.md) stay only if the terms of the tool that generated them allow this use; otherwise they are replaced with SVG artwork (B4). The asset inventory records the tool and its terms.

## Release formats

Releases of the manuscript, once authorized, are published as Markdown and PDF (B6).
