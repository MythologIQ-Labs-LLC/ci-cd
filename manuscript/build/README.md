# Assembled editions and build receipt

> **Working source candidate; PDF deferred to publication packaging:** Under the [owner-approved gate separation](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/7#issuecomment-7749265594), manuscript integration requires source and assembled Markdown consistency and independent acceptance, not PDF regeneration. The existing PDF is a prior working candidate and does not reflect the latest policy-consistency corrections or the independent-acceptance corrections. It is not the current manuscript or an approved release. Regenerate it from the accepted, frozen source under [R21](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/26), then verify both outputs and refresh the full build receipt before publication.

Current assembled Markdown (source including the independent-acceptance corrections): 932,175 UTF-8 bytes, SHA-256 `b9bc42dfbdbebef07bd1cfe90a0c8ae7285d4477f26a18f7e85e9e18170eac6f`, written by `build_book.py` and confirmed current by `build_book.py --check`. The candidate that was reviewed (`762eb72`, source corrections at `ea54bb6`) was 932,052 bytes, SHA-256 `7842d65be5e6a709d1380128b0d5997c2bc675486be7d63cd0c5f49f71d3d8e3`; its source-to-assembly comparison is in the [verification receipt](https://github.com/MythologIQ-Labs-LLC/ci-cd/pull/74#issuecomment-7747988280). The independent acceptance review, its findings and the corrections made for them are recorded on [R20](https://github.com/MythologIQ-Labs-LLC/ci-cd/issues/25).

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

This folder holds the whole book assembled in reading order, in the two formats the owner chose on 14 December 2026:

- [Markdown edition](engineering-trustworthy-software-delivery.md): one file for reading on GitHub. Diagrams and formulas render there.
- [Prior PDF print candidate (not synchronized)](engineering-trustworthy-software-delivery.pdf): historical working edition, letter size, with a linked contents list and PDF bookmarks.

Both are generated. The source of truth stays in [`manuscript/book/`](../book/README.md) and [`manuscript/figures/`](../figures/README.md); edit those files and rebuild rather than editing the outputs. Neither output is a final publication, a license grant or an independent review.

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

- Every heading gets an identifier that is unique across the book (499 headings and 6 part headings in this build), so links between files become links within the one document.
- Links to code, experiment results and workflow templates point at the repository on GitHub.
- Figure paths are rewritten relative to this folder, so the same 21 figures resolve on GitHub and in the PDF.
- Each source file repeats its status line for readers who open it alone. The assembled editions state it once, in the title block.
- The script refuses to write the book if any internal link, heading fragment or figure fails to resolve. A planted bad fragment, missing page and missing figure were each reported and blocked the write.

Text, tables, numbers and formulas are otherwise copied unchanged. A check of the 41 sources against the assembled file found all 21 figures, all 50 displayed formula blocks and every numeric token present; the only tokens absent are the five "v0.20" labels in the laboratory pages' status lines, which the single title-block status replaces.

## What the PDF does not show

Neither tool on the build machine renders Mermaid diagrams or TeX, and no extra renderer was installed for this build. So the PDF differs from the Markdown edition in two ways:

- **Diagrams:** each of the 15 Mermaid diagrams prints as its source, under a note saying so.
- **Formulas:** each of the 54 formulas prints as formatted text, with italics, subscripts and superscripts, fractions written with a slash and binomial coefficients as C(n, k). The Markdown edition shows them typeset.

The 21 figures are SVG files and print as vector graphics. LibreOffice does not produce byte-identical PDFs between runs, so the PDF is identified by the hash below rather than checked byte for byte.

## Historical receipt for the prior PDF and Markdown build

Rebuilt on 15 December 2026 from `main` at 113166a plus the reviewer-wording change in its pull request.

| Output | Size | SHA-256 |
|---|---|---|
| `engineering-trustworthy-software-delivery.md` | 931,640 bytes, 41 source files | `5d57c98b39468f1d5da6ef39b059691cfdea92c030f88cb0837f8b2b7d04e2ff` |
| `engineering-trustworthy-software-delivery.pdf` | 4,503,013 bytes, 321 letter pages | `2f02c544f2002fc3115f2c567db4b8190ad0ee6ac6a94fabb001ca2a3e6479a4` |

Tools: Python 3.13.18, pandoc 3.1.3, LibreOffice 24.2.7.2 (headless).

Historical checks run on that prior tree (not evidence of successor execution):

- `build_book.py --check`: book current.
- Relative-link check over `manuscript/` and `docs/`, including the assembled file's heading anchors: 0 broken.
- `python3 manuscript/figures/build_experiment_figures.py --check`: figures current; figure unit tests pass.
- All five laboratory scripts reproduce their retained expected outputs.
- PDF readback: pages were rendered to images and inspected for the title block, contents list, headings, tables, figures, formulas and diagram notes; text extraction found no unconverted TeX.

## Known limitations

- The PDF has no page numbers in its contents list; the entries are links, and the PDF's bookmarks give the same structure.
- Per-file navigation lines (such as "Introduction · Contents") are kept, and their "Contents" links lead to the contents page on GitHub.
- Wide grid figures stay hard to read on narrow screens, and one chapter 2 legend relies on color; both are logged in the [figure inventory](../figures/README.md).
- Status lines in the laboratory pages still say "based on v0.20". The five laboratory scripts no longer carry that line; their first line now states their MIT licence, matching `LICENSES/MIT-files.txt`.
