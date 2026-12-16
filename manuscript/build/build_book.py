"""Assemble the working textbook into one Markdown file and render a PDF.

The chapters, practice material and reference files stay the source of truth.
This script reads them in reading order, gives every heading an identifier
that is unique across the whole book, rewrites links between the files so
they point inside the single document, and points links to code, results and
workflows at the repository. It refuses to write the book when any internal
link, fragment or image cannot be resolved.

Usage (from the repository root):

    python manuscript/build/build_book.py            # write the Markdown edition
    python manuscript/build/build_book.py --check    # compare with the committed file
    python manuscript/build/build_book.py --pdf      # also render the PDF

The PDF route uses pandoc to write an OpenDocument file and LibreOffice to
print it. LibreOffice does not produce byte-identical PDFs between runs, so
the PDF is recorded by its SHA-256 in the build receipt rather than checked.
Neither tool here renders Mermaid or TeX, so the PDF prints each Mermaid
diagram as its source and each formula as formatted text (fractions written
with a slash); the Markdown edition on GitHub renders both.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "manuscript" / "book"
BUILD = ROOT / "manuscript" / "build"
OUT_MD = BUILD / "engineering-trustworthy-software-delivery.md"
OUT_PDF = BUILD / "engineering-trustworthy-software-delivery.pdf"
REPO_URL = "https://github.com/MythologIQ-Labs-LLC/ci-cd/blob/main/"

TITLE = "Engineering Trustworthy Software Delivery"
AUTHOR = "Kevin Knapp"
STATUS = (
    "Public working manuscript, evidence-restored edition, assembled for reading. "
    "Rights reserved pending clearance. Independent technical and editorial "
    "review (by a qualified human or a separate agent) required before final "
    "publication; final publication not authorized."
)
# Each source file repeats its status line for readers who open it alone; the
# assembled edition states it once, in the title block.
FILE_STATUS = re.compile(r"^\*Public working manuscript[^*]*\*$")

# Reading order: (part title or None, repository-relative path).
PARTS: list[tuple[str, list[str]]] = [
    ("Front matter", [
        "manuscript/book/front-matter/preface.md",
        "manuscript/book/front-matter/introduction.md",
        "manuscript/book/front-matter/reader-guide.md",
    ]),
    ("Chapters", [f"manuscript/book/chapters/{name}" for name in (
        "01-assurance-opening.md",
        "02-qualification-cadence.md",
        "03-change-propagation.md",
        "04-agentic-development-saturation.md",
        "05-pipeline-complexity.md",
        "06-execution-environment-equivalence.md",
        "07-product-quality.md",
        "08-lifecycle-portfolio-economics.md",
        "09-procedural-efficacy.md",
        "10-engineering-control-evaluation.md",
    )]),
    ("Chapter supplements", [
        "manuscript/book/reference/03-input-consumption-binding.md",
        "manuscript/book/reference/supply-chain-trust.md",
        "manuscript/book/reference/08-evidence-companion.md",
    ]),
    ("Practice", [
        "manuscript/book/practice/harbor-dispatch-case.md",
        "manuscript/book/practice/harbor-dispatch-solutions.md",
        "manuscript/book/practice/integrated-decision-framework.md",
        "manuscript/book/practice/labs/assurance.md",
        "manuscript/book/practice/labs/cadence.md",
        "manuscript/book/practice/labs/environment.md",
        "manuscript/book/practice/labs/recovery.md",
        "manuscript/book/practice/labs/governance.md",
    ]),
    ("Worked solutions", [f"manuscript/book/practice/{name}" for name in (
        "01-assurance-solutions.md",
        "02-cadence-solutions.md",
        "03-invalidation-solutions.md",
        "04-saturation-solutions.md",
        "05-complexity-solutions.md",
        "06-equivalence-solutions.md",
        "07-quality-solutions.md",
        "08-economics-solutions.md",
        "09-governance-solutions.md",
        "10-control-evaluation-solutions.md",
    )]),
    ("Reference", [
        "manuscript/book/reference/end-to-end-example.md",
        "manuscript/book/reference/foundations-coverage.md",
        "manuscript/book/reference/glossary.md",
        "manuscript/book/reference/notation.md",
        "manuscript/book/reference/subject-index.md",
        "manuscript/book/reference/bibliography.md",
        "manuscript/figures/README.md",
    ]),
]

HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")
FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})")
# Inline links and images, excluding reference-style definitions.
LINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(([^()\s]*(?:\([^()]*\))?[^()\s]*)(\s+\"[^\"]*\")?\)")


def github_slug(text: str) -> str:
    """Approximate GitHub's heading anchors for the text of one heading."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)  # keep link text
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("`", "")
    text = unicodedata.normalize("NFKC", text).lower()
    out = []
    for ch in text:
        cat = unicodedata.category(ch)
        if ch in "-_ " or cat[0] in "LN" or cat == "Mn":
            out.append("-" if ch == " " else ch)
    return "".join(out)


def file_key(rel: str) -> str:
    stem = rel.removeprefix("manuscript/").removesuffix(".md")
    return re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")


def split_lines(text: str):
    """Yield (line, in_fence) for each line of a Markdown document."""
    fence = None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if fence is None and m:
            fence = m.group(1)[0] * 3
            yield line, True
            continue
        if fence is not None:
            if line.strip().startswith(fence):
                fence = None
            yield line, True
            continue
        yield line, False


def collect_headings(rel: str, text: str) -> dict[str, str]:
    """Map each GitHub fragment in a file to the book-wide identifier."""
    key = file_key(rel)
    seen: dict[str, int] = {}
    ids: dict[str, str] = {}
    for line, fenced in split_lines(text):
        if fenced:
            continue
        m = HEADING.match(line)
        if not m:
            continue
        slug = github_slug(m.group(2))
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        frag = slug if n == 0 else f"{slug}-{n}"
        ids[frag] = f"{key}--{frag}"
    return ids


def assemble() -> tuple[str, list[str]]:
    files = [rel for _, group in PARTS for rel in group]
    texts = {rel: (ROOT / rel).read_text(encoding="utf-8") for rel in files}
    ids = {rel: collect_headings(rel, texts[rel]) for rel in files}
    top = {rel: next(iter(ids[rel].values())) for rel in files}
    problems: list[str] = []

    def rewrite(rel: str, match: re.Match) -> str:
        bang, label, target, title = match.groups()
        title = title or ""
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("//"):
            return match.group(0)
        path, _, frag = target.partition("#")
        here = posixpath.dirname(rel)
        if path:
            dest = posixpath.normpath(posixpath.join(here, path))
        else:
            dest = rel
        if bang:
            if not (ROOT / dest).is_file():
                problems.append(f"{rel}: missing image {target}")
            # Relative to the assembled file, so GitHub and pandoc both resolve it.
            src = posixpath.relpath(dest, OUT_MD.parent.relative_to(ROOT).as_posix())
            return f"{bang}[{label}]({src}{title})"
        if dest in ids:
            if not frag:
                anchor = top[dest]
            elif frag in ids[dest]:
                anchor = ids[dest][frag]
            else:
                problems.append(f"{rel}: no heading #{frag} in {dest}")
                anchor = top[dest]
            return f"[{label}](#{anchor}{title})"
        if not (ROOT / dest).exists():
            problems.append(f"{rel}: missing link target {target}")
        url = REPO_URL + dest + (f"#{frag}" if frag else "")
        return f"[{label}]({url}{title})"

    out = [
        "---",
        f"title: \"{TITLE}\"",
        f"author: \"{AUTHOR}\"",
        f"subtitle: \"{STATUS}\"",
        "---",
        "",
        "<!-- Generated by manuscript/build/build_book.py from the files under "
        "manuscript/book and manuscript/figures/README.md. Edit those files, "
        "not this one. -->",
        "",
    ]
    for part, group in PARTS:
        out += [f"<a id=\"part-{file_key(part)}\"></a>", "", f"# {part}", ""]
        for rel in group:
            key_ids = ids[rel]
            frags = iter(key_ids.values())
            for line, fenced in split_lines(texts[rel]):
                if not fenced:
                    if FILE_STATUS.match(line):
                        continue
                    m = HEADING.match(line)
                    if m:
                        level = len(m.group(1)) + 1  # parts take level 1
                        anchor = next(frags)
                        head = LINK.sub(lambda mm: rewrite(rel, mm), m.group(2))
                        out += [f"<a id=\"{anchor}\"></a>", "", f"{'#' * min(level, 6)} {head}"]
                        continue
                    line = LINK.sub(lambda mm: rewrite(rel, mm), line)
                out.append(line)
            out.append("")
    text = "\n".join(out).rstrip("\n") + "\n"
    return text, problems


def pdf_markdown(text: str) -> str:
    """Prepare the assembled text for print."""
    lines, out, mermaid_fence = text.split("\n"), [], None
    for line in lines:
        m = re.fullmatch(r"\s*(```|~~~)\s*mermaid\s*", line)
        if mermaid_fence is None and m:
            out.append("*Diagram source (Mermaid). The Markdown edition on GitHub "
                       "renders this diagram; the print candidate shows its source.*")
            out.append("")
            out.append(f"{m.group(1)}text")
            mermaid_fence = m.group(1)
            continue
        if mermaid_fence and line.strip() == mermaid_fence:
            mermaid_fence = None
        out.append(line)
    text = "\n".join(out)
    # LibreOffice does not refresh a table-of-contents field when converting
    # without a user interface, so print a linked list of parts and files.
    toc = ["# Contents", ""]
    for anchor, hashes, title in re.findall(
            r'<a id="([^"]+)"></a>\n\n(#{1,2}) ([^\n]+)', text):
        indent = "    " if len(hashes) == 2 else ""
        toc.append(f"{indent}- [{title}](#{anchor})")
    end = text.index("\n---\n", 4) + 5
    text = text[:end] + "\n" + "\n".join(toc) + "\n" + text[end:]
    # The web edition marks headings with HTML anchors, which the ODT writer
    # drops; give pandoc the same identifiers as heading attributes instead.
    return re.sub(r'<a id="([^"]+)"></a>\n\n(#{1,6} [^\n]+)', r"\2 {#\1}", text)


def _braced(tex: str, i: int) -> tuple[str, int]:
    """Return the brace group starting at tex[i] (or one token) and the next index."""
    while i < len(tex) and tex[i] == " ":
        i += 1
    if i < len(tex) and tex[i] == "{":
        depth, j = 0, i
        while j < len(tex):
            depth += {"{": 1, "}": -1}.get(tex[j], 0)
            if depth == 0:
                return tex[i + 1:j], j + 1
            j += 1
        raise ValueError(f"unbalanced braces in {tex!r}")
    if i < len(tex) and tex[i] == "\\":
        m = re.match(r"\\[A-Za-z]+", tex[i:])
        return m.group(0), i + len(m.group(0))
    return tex[i:i + 1], i + 1


def _group(arg: str) -> str:
    arg = linear_tex(arg)
    return arg if re.fullmatch(r"[A-Za-z0-9.]+|\\[A-Za-z]+", arg.strip()) else f"\\left({arg}\\right)"


def linear_tex(tex: str) -> str:
    """Rewrite fractions and binomials linearly so they can print without a math engine."""
    tex = re.sub(r"\\operatorname\{([^}]*)\}", r"\\mathrm{\1}", tex)
    # Limits set beside the operator, as in running text.
    tex = re.sub(r"\\(sum|prod|bigcup|bigcap|bigwedge)(?=\s*_)", r"\\\1\\nolimits", tex)
    out, i = [], 0
    while i < len(tex):
        m = re.match(r"\\(frac|binom)(?![A-Za-z])", tex[i:])
        if not m:
            out.append(tex[i])
            i += 1
            continue
        top, i = _braced(tex, i + len(m.group(0)))
        bottom, i = _braced(tex, i)
        if m.group(1) == "frac":
            out.append(f"{_group(top)}/{_group(bottom)}")
        else:
            out.append(f"\\mathrm{{C}}\\left({linear_tex(top)},{linear_tex(bottom)}\\right)")
    return "".join(out)


def _math_nodes(node, found):
    if isinstance(node, dict):
        if node.get("t") == "Math":
            found.append(node)
        for value in node.values():
            _math_nodes(value, found)
    elif isinstance(node, list):
        for value in node:
            _math_nodes(value, found)


def print_math(pandoc: str, doc: dict) -> int:
    """Replace TeX math with formatted text (italics, sub- and superscripts).

    The print route has no math renderer, so each formula becomes ordinary
    text; display formulas sit on their own line. Returns the formula count.
    """
    nodes: list[dict] = []
    _math_nodes(doc, nodes)
    if not nodes:
        return 0
    marker = "PRINTMATHSEPARATOR"
    source = f"\n\n{marker}\n\n".join(
        "$" + " ".join(linear_tex(n["c"][1]).split()) + "$" for n in nodes)
    result = subprocess.run(
        [pandoc, "--from", "markdown+tex_math_dollars", "--to", "html", "--wrap", "none"],
        input=source, capture_output=True, text=True, check=True)
    if "Could not convert TeX math" in result.stderr:
        raise SystemExit("formula left as TeX in print route:\n" + result.stderr)
    converted = json.loads(subprocess.run(
        [pandoc, "--from", "html", "--to", "json"],
        input=result.stdout, capture_output=True, text=True, check=True).stdout)
    paras = [b for b in converted["blocks"]
             if not (b["t"] == "Para" and b["c"] == [{"t": "Str", "c": marker}])]
    if len(paras) != len(nodes) or any(b["t"] != "Para" for b in paras):
        raise SystemExit("formula conversion lost alignment")
    for node, para in zip(nodes, paras):
        inlines = para["c"]
        if node["c"][0]["t"] == "DisplayMath":
            inlines = [
                {"t": "LineBreak"}] + inlines + [{"t": "LineBreak"}]
        node.clear()
        node.update({"t": "Span", "c": [["", ["math"], []], inlines]})
    return len(nodes)


# Width of the text block on the letter page that pandoc's default ODT uses.
PRINT_WIDTH = "6.5in"


def fit_images(node, count: list[int] | None = None) -> int:
    """Give every figure the width of the text block.

    The figures are drawn wider than a letter page's text block, and the ODT
    writer places an image at its natural size, so without a width the right
    side of each wide figure falls off the page. Height follows the aspect
    ratio. Returns the number of images changed.
    """
    count = [0] if count is None else count
    if isinstance(node, dict):
        if node.get("t") == "Image":
            attrs = node["c"][0][2]
            attrs[:] = [kv for kv in attrs if kv[0] not in ("width", "height")]
            attrs.append(["width", PRINT_WIDTH])
            count[0] += 1
        for value in node.values():
            fit_images(value, count)
    elif isinstance(node, list):
        for value in node:
            fit_images(value, count)
    return count[0]


def render_pdf(text: str) -> dict:
    pandoc = shutil.which("pandoc")
    soffice = shutil.which("soffice")
    if not pandoc or not soffice:
        raise SystemExit("pandoc and LibreOffice (soffice) are required for --pdf")
    with tempfile.TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        odt = tmpdir / OUT_PDF.with_suffix(".odt").name
        doc = json.loads(subprocess.run(
            [pandoc, "--from", "markdown+tex_math_dollars", "--to", "json"],
            input=pdf_markdown(text), capture_output=True, text=True, check=True, cwd=ROOT).stdout)
        formulas = print_math(pandoc, doc)
        figures = fit_images(doc)
        subprocess.run([
            pandoc, "--from", "json", "--to", "odt",
            "--resource-path", str(OUT_MD.parent), "-o", str(odt),
        ], input=json.dumps(doc), text=True, check=True, cwd=ROOT)
        subprocess.run([
            soffice, "--headless", "--convert-to", "pdf", "--outdir", str(tmpdir), str(odt),
        ], check=True, cwd=tmpdir, stdout=subprocess.DEVNULL)
        shutil.copyfile(odt.with_suffix(".pdf"), OUT_PDF)
    versions = {
        "pandoc": subprocess.run([pandoc, "--version"], capture_output=True, text=True).stdout.split("\n")[0],
        "libreoffice": subprocess.run([soffice, "--version"], capture_output=True, text=True).stdout.strip(),
    }
    return {"pdf": OUT_PDF.relative_to(ROOT).as_posix(),
            "sha256": hashlib.sha256(OUT_PDF.read_bytes()).hexdigest(),
            "bytes": OUT_PDF.stat().st_size, "formulas_as_text": formulas,
            "figures_fitted": figures, **versions}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="compare with the committed edition")
    parser.add_argument("--pdf", action="store_true", help="also render the PDF")
    args = parser.parse_args()
    text, problems = assemble()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        print(f"{len(problems)} unresolved link(s); book not written", file=sys.stderr)
        return 1
    if args.check:
        current = OUT_MD.read_text(encoding="utf-8") if OUT_MD.exists() else ""
        if current != text:
            print(f"{OUT_MD.relative_to(ROOT)} is out of date; run build_book.py", file=sys.stderr)
            return 1
        print("book current")
        return 0
    OUT_MD.write_text(text, encoding="utf-8")
    print(json.dumps({"markdown": OUT_MD.relative_to(ROOT).as_posix(),
                      "sha256": hashlib.sha256(text.encode()).hexdigest(),
                      "files": sum(len(g) for _, g in PARTS)}, indent=2))
    if args.pdf:
        print(json.dumps(render_pdf(text), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
