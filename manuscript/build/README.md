# Assembled editions and build receipt

> **Closeout draft, pending rebuild:** This branch contains the three owner-authorized policy-consistency source corrections and their corresponding assembled Markdown text changes. The PDF and the historical build receipt below still describe the prior working candidate. Run the canonical builder with `--pdf`, then `--check`, refresh the receipt and verify both outputs before merge or release. Neither this branch nor the previous PDF constitutes independent acceptance.

*Public working manuscript, evidence-restored edition. Rights reserved pending clearance. Independent technical and editorial review (by a qualified human or a separate agent) required before final publication; final publication not authorized.*

This folder holds the whole book assembled in reading order, in the two formats the owner chose on 14 December 2026:

- [Markdown edition](engineering-trustworthy-software-delivery.md): one file for reading on GitHub. Diagrams and formulas render there.
- [PDF print candidate](engineering-trustworthy-software-delivery.pdf): letter size, with a linked contents list and PDF bookmarks.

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

## Receipt for this build

Rebuilt on 15 December 2026 from `main` at 113166a plus the reviewer-wording change in its pull request.

| Output | Size | SHA-256 |
|---|---|---|
| `engineering-trustworthy-software-delivery.md` | 931,640 bytes, 41 source files | `5d57c98b39468f1d5da6ef39b059691cfdea92c030f88cb0837f8b2b7d04e2ff` |
| `engineering-trustworthy-software-delivery.pdf` | 4,503,013 bytes, 321 letter pages | `2f02c544f2002fc3115f2c567db4b8190ad0ee6ac6a94fabb001ca2a3e6479a4` |

Tools: Python 3.13.18, pandoc 3.1.3, LibreOffice 24.2.7.2 (headless).

Checks run on the same tree:

- `build_book.py --check`: book current.
- Relative-link check over `manuscript/` and `docs/`, including the assembled file's heading anchors: 0 broken.
- `python3 manuscript/figures/build_experiment_figures.py --check`: figures current; figure unit tests pass.
- All five laboratory scripts reproduce their retained expected outputs.
- PDF readback: pages were rendered to images and inspected for the title block, contents list, headings, tables, figures, formulas and diagram notes; text extraction found no unconverted TeX.

## Known limitations

- The PDF has no page numbers in its contents list; the entries are links, and the PDF's bookmarks give the same structure.
- Per-file navigation lines (such as "Introduction · Contents") are kept, and their "Contents" links lead to the contents page on GitHub.
- Wide grid figures stay hard to read on narrow screens, and one chapter 2 legend relies on color; both are logged in the [figure inventory](../figures/README.md).
- Status lines in the laboratory scripts still say "based on v0.20"; those files belong to the laboratory maintainers and are left unchanged here.
