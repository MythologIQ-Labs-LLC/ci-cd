# Assembled editions and build receipt

> **Published edition, 23 December 2026.** All rights reserved; see [RIGHTS.md](../../RIGHTS.md). The assembled [Markdown](engineering-trustworthy-software-delivery.md) and [PDF](engineering-trustworthy-software-delivery.pdf) are built from the same 41 source files; their hashes and checks are in the receipt below. The first edition, v1.0.0 of 16 December 2026, was accepted by separate agent review, not human peer review; its publication records are in [issue #26](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/26). That review did not cover the fuzzing section added to Chapter 1 since.

**Which edition.** The two files now in this folder are the edition of 23 December 2026, which has no tag. It adds the fuzzing section of Chapter 1 to the first edition, whose files are at the [`v1.0.0` tag](https://github.com/MythologIQ-Labs-LLC/ci-cd/tree/v1.0.0/manuscript/build).

This folder holds the whole book assembled in reading order, in the two formats the owner chose on 14 December 2026:

- [Markdown edition](engineering-trustworthy-software-delivery.md): one file for reading on GitHub. Diagrams and formulas render there.
- [PDF](engineering-trustworthy-software-delivery.pdf): letter size, with a linked contents list and PDF bookmarks.

Both are generated. The source of truth stays in [`manuscript/book/`](../book/README.md) and [`manuscript/figures/`](../figures/README.md); edit those files and rebuild rather than editing the outputs. Neither output is a license grant or a human peer review.

## How to rebuild

From the repository root:

```sh
python3 manuscript/build/build_book.py            # write the Markdown edition
python3 manuscript/build/build_book.py --check    # fail if the Markdown edition is stale
python3 manuscript/build/build_book.py --pdf      # also render the PDF
```

The Markdown edition needs only Python 3. The PDF route also needs pandoc and LibreOffice.

## What the assembly does

[`build_book.py`](build_book.py) reads 41 files in the order of the [book contents](../book/README.md): front matter, the ten chapters, the three chapter supplements, the practice case and five laboratories, the ten worked solutions, and the reference material including the [figure inventory](../figures/README.md). The contents page itself is replaced by a generated contents list.

- Every heading gets an identifier that is unique across the book (500 headings and 6 part headings in this build), so links between files become links within the one document.
- Links to code, experiment results and workflow templates point at the repository on GitHub.
- Figure paths are rewritten relative to this folder, so the same 21 figures resolve on GitHub and in the PDF.
- Each source file repeats its status line for readers who open it alone. The assembled editions state it once, in the title block.
- The script refuses to write the book if any internal link, heading fragment or figure fails to resolve. A planted bad fragment, missing page and missing figure were each reported and blocked the write.

Text, tables, numbers and formulas are otherwise copied unchanged. A check of the 41 sources against the assembled file found all 21 figures, all 50 displayed formula blocks and every numeric token present; the only tokens absent are the five "v0.20" labels in the laboratory pages' status lines, which the single title-block status replaces.

## What the PDF does not show

Neither tool on the build machine renders Mermaid diagrams or TeX, and no extra renderer was installed for this build. So the PDF differs from the Markdown edition in two ways:

- **Diagrams:** each of the 15 Mermaid diagrams prints as its source, under a note saying so.
- **Formulas:** each of the 54 formulas prints as formatted text, with italics, subscripts and superscripts, fractions written with a slash and binomial coefficients as C(n, k). The Markdown edition shows them typeset.

The 21 figures are SVG files and print as vector graphics. Each is drawn wider than the text block of a letter page, so the PDF route scales every figure to the 6.5-inch text width; text inside the wide grid figures is small in print and can be enlarged on screen. LibreOffice does not produce byte-identical PDFs between runs, so the PDF is identified by the hash below rather than checked byte for byte.

## Receipt for the edition of 23 December 2026 (not tagged)

Built on 23 December 2026 with `python3 manuscript/build/build_book.py --pdf` after a section on fuzzing was added to Chapter 1, with matching rows in the foundations coverage map, the subject index and the bibliography. It was rebuilt the same day to carry the edition date that the owner chose, with no change beyond that edition wording. A separate agent review of the changes since v1.0.0, with its scope and limits, is recorded in [pull request 82](https://github.com/MythologIQ-Labs-LLC/ci-cd/pull/82). It is not human peer review. The receipt of the first edition, v1.0.0, follows this one.

| Output | Size | SHA-256 |
|---|---|---|
| `engineering-trustworthy-software-delivery.md` | 942,477 bytes, 41 source files | `cdf7c2fba3b0b81873f3a09ea998a20e4b9e4d45034c002def66a40d5d6afa54` |
| `engineering-trustworthy-software-delivery.pdf` | 4,550,039 bytes, 316 letter pages | `64d95789e8849514ab6d3b6c7906d3b525b91673d4cf04703aefd4c61a79bda2` |

Tools: Python 3.13.18, pandoc 3.1.3, LibreOffice 24.2.7.2 (headless), on Linux x86_64. PDF checks used pypdf 6.17.0 and poppler 24.02.0.

- Build: 54 formulas converted to text and 21 figures fitted; `build_book.py --check` reports the book current.
- PDF structure: tagged, language `en-US`, all fonts embedded. 507 bookmarks (the contents list plus one for each of the 506 headings), every one with a valid destination. 1,071 internal links, all resolving, and 539 external links. The same script run on the v1.0.0 PDF gives the counts in that edition's receipt.
- PDF content: all 506 headings found in the extracted text; 144 tables and 21 figures tagged; no unconverted display TeX. The title page and the two pages that hold the new section were rendered and inspected; no other page was re-inspected by eye.

## Receipt for the first edition, v1.0.0

This receipt describes the files at the `v1.0.0` tag, not the current files in this folder.

Built on 16 December 2026 with `python3 manuscript/build/build_book.py --pdf` from the 41 source files of the published edition, then checked with `build_book.py --check`, which reports the book current.

| Output | Size | SHA-256 |
|---|---|---|
| `engineering-trustworthy-software-delivery.md` | 934,619 bytes, 41 source files | `8667f149684bf26ca6cbe612384a3a5e2340b20fcd6ab832a50534477966b1ad` |
| `engineering-trustworthy-software-delivery.pdf` | 4,507,367 bytes, 314 letter pages | `6c7c70d55186464027540e17dd358a4fd190447e8b34d4312e7604d427fb85cb` |

Tools: Python 3.13.18, pandoc 3.1.3, LibreOffice 24.2.7.2 (headless), on Linux x86_64. PDF checks used pypdf 6.17.0 and poppler 24.02.0.

Checks run on these two files:

- Build: 54 formulas converted to text and 21 figures fitted.
- PDF structure: tagged, language `en-US`, title and author set, all fonts embedded. 506 bookmarks (the contents list plus one for each of the 505 headings), every one with a valid destination. 1,062 internal links, all resolving, and 521 external links.
- PDF content against the Markdown edition: all 505 headings found in the extracted text; 143 tables and 21 figures tagged, matching the Markdown counts; 15 diagram-source notes; no unconverted TeX.
- Figures: the tagged bounding box of each of the 21 figures lies inside the text block. The title page and one wide grid figure page were rendered to images and inspected; the other figure pages were not re-inspected by eye for this build.
- Status and corrections: the extracted PDF text carries the published status line and the corrected citation passages, and none of the superseded working-status wording or removed third-party copy addresses.

The native qualification results for the head of the publication pull request, whose tree the published commit carries unchanged (`proofs/verify_local.py`, the figure check and the builder check), the independent review of the package and the owner's authorization are recorded in [issue #26](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/26).

## Receipt for the prior build of 15 December 2026 (historical; superseded)

Built on 15 December 2026 from the accepted manuscript source: the tree of `b5623a2`, merged to `main` unchanged as `9a15505` ([pull request 74](https://github.com/MythologIQ-Labs-LLC/ci-cd/pull/74)), with the figure-fitting change to the PDF route made in this pull request. That change does not alter the Markdown edition.

| Output | Size | SHA-256 |
|---|---|---|
| `engineering-trustworthy-software-delivery.md` | 932,175 bytes, 41 source files | `b9bc42dfbdbebef07bd1cfe90a0c8ae7285d4477f26a18f7e85e9e18170eac6f` |
| `engineering-trustworthy-software-delivery.pdf` | 4,498,224 bytes, 313 letter pages | `e7ccaf5d0ea81ec2299809e94fc77cc36c1ba51f03ca8620966922a5c535d39d` |

Tools: Python 3.13.18, pandoc 3.1.3, LibreOffice 24.2.7.2 (headless), on Linux x86_64. PDF checks used pypdf 6.17.0 and poppler 24.02.0.

Checks run on the same tree:

- `build_book.py --pdf`, then `build_book.py --check`: book current; 54 formulas converted to text and 21 figures fitted.
- `python3 proofs/verify_local.py`: 46 of 46 checks pass at `b5623a2`.
- `python3 manuscript/figures/build_experiment_figures.py --check`: figures current.
- All five laboratory scripts reproduce their retained expected outputs.
- PDF structure: tagged, language `en-US`, title and author set, all fonts embedded. 506 bookmarks (the contents list plus one for each of the 505 headings), every one with a valid destination. 1,062 internal links, all resolving, and 512 external links.
- PDF content against the Markdown edition: all 505 headings found in the extracted text; 143 tables and 21 figures tagged, matching the Markdown counts; 15 diagram-source notes; no unconverted TeX.
- PDF readback: the title block, contents list, a formula page, a diagram page and all 21 figure pages were rendered to images and inspected. Every figure lies inside the text block; none is cut off.
- Disclosure: the extracted PDF text contains none of the strings removed by the independent-acceptance corrections, and each corrected passage is present.

Earlier builds are superseded and should not be distributed as current: this one, and the working Markdown of 16 December 2026 that preceded publication (934,798 bytes, SHA-256 `1ffcf3c2f7a225bd4c3e856cae1d3f4407289eabdc93f1a162ba16e194247f4a`). An older PDF (4,503,013 bytes, 321 pages, SHA-256 `2f02c544f2002fc3115f2c567db4b8190ad0ee6ac6a94fabb001ca2a3e6479a4`) predates the acceptance corrections and cut off the right side of figures wider than the page.

## Known limitations

- The PDF has no page numbers in its contents list; the entries are links, and the PDF's bookmarks give the same structure.
- Per-file navigation lines (such as "Introduction · Contents") are kept, and their "Contents" links lead to the contents page on GitHub.
- In the PDF, figures carry no alternative-text attribute of their own; each figure's description is printed as the caption directly beneath it. No screen reader or other assistive technology was used to check the PDF.
- Narrow table columns in the PDF break some long words across lines.
- Wide grid figures stay hard to read on narrow screens, and one chapter 2 legend relies on color; both are logged in the [figure inventory](../figures/README.md).
- Status lines in the laboratory pages still say "based on v0.20". The five laboratory scripts no longer carry that line; their first line now states their MIT licence, matching `LICENSES/MIT-files.txt`.
