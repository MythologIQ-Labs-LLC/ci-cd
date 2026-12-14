"""Build the experiment figures from retained raw output.

Reads proofs/results/detector-overlap.json and proofs/results/snapshot-coherence.json
and writes 01-detector-overlap.svg and 03-snapshot-coherence.svg beside this file.
Each sibling module named fig_*.py adds further figures: it defines
FIGURES = {"<output>.svg": ("<results file>", builder)}, where builder takes the
parsed results (a name under data/ is read from this directory, any other name
from proofs/results; JSON, or CSV text for .csv files) and returns the SVG text, usually
via the text() and svg() helpers imported from this module.
Every number and cell in the figures comes from those files; nothing is typed in.

    python manuscript/figures/build_experiment_figures.py          # write
    python manuscript/figures/build_experiment_figures.py --check  # compare only
"""
import importlib.util
import json
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent.parent / "proofs" / "results"

PORTFOLIO_LABELS = {
    "K1-full": "Reference + equality + bounds",
    "K2-duplicate": "Two equality checks",
    "K3-simplified": "Equality + bounds",
    "K4-reference": "Reference alone",
    "K5-oracle-error": "Faulty reference + equality",
    "K3-bounds-skipped": "Equality + bounds, bounds missing",
}
MECHANISM_LABELS = {
    "M1-sequential": "M1 sequential",
    "M2-pre-post": "M2 pre/post",
    "M3-manifest": "M3 manifest",
    "M4-conservative": "M4 conservative",
}


def text(x, y, value, size=14, weight=None, anchor=None, fill="#172033"):
    attrs = f'x="{x}" y="{y}" font-size="{size}" fill="{fill}"'
    if weight:
        attrs += f' font-weight="{weight}"'
    if anchor:
        attrs += f' text-anchor="{anchor}"'
    return f"<text {attrs}>{escape(value)}</text>"


def svg(width, height, title, desc, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="t d" font-family="Arial, sans-serif">'
        f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>'
        f'<rect width="{width}" height="{height}" fill="white"/>' + "".join(body) + "</svg>\n"
    )


def detector_figure(data):
    portfolios = data["portfolios"]
    order = ["K1-full", "K2-duplicate", "K3-simplified", "K4-reference", "K5-oracle-error", "K3-bounds-skipped"]
    scale_max = max(p["faulty"] for p in portfolios.values())
    bar_w, x0, row_h, top = 230, 290, 54, 92
    body = [
        text(20, 32, "Constructed detector portfolios: one obligation, 900 combinations", 18, "bold"),
        text(20, 56, f"Bars are counts of {scale_max} faulty and {scale_max} legitimate combinations.", 13, fill="#475569"),
        text(x0, 80, "Faulty admitted", 13, "bold"),
        text(x0 + bar_w + 40, 80, "Legitimate refused", 13, "bold"),
    ]
    desc_parts = []
    for i, key in enumerate(order):
        p = portfolios[key]
        y = top + i * row_h
        body.append(text(20, y + 18, PORTFOLIO_LABELS[key], 14))
        if p["held_unknown"] == p["combinations"]:
            note = f"All {p['combinations']} held: a mandatory result was missing"
            body.append(text(x0, y + 18, note, 13, fill="#475569"))
            desc_parts.append(f"{PORTFOLIO_LABELS[key]}: all {p['combinations']} combinations held")
            continue
        for col, (value, colour) in enumerate(((p["missed"], "#b4532a"), (p["refused_legitimate"], "#64748b"))):
            bx = x0 + col * (bar_w + 40)
            width = round(bar_w * value / scale_max)
            body.append(f'<rect x="{bx}" y="{y + 4}" width="{bar_w}" height="20" fill="#eef1f4"/>')
            if width:
                body.append(f'<rect x="{bx}" y="{y + 4}" width="{width}" height="20" fill="{colour}"/>')
            body.append(text(bx + bar_w + 6, y + 19, str(value), 13))
        desc_parts.append(f"{PORTFOLIO_LABELS[key]}: {p['missed']} faulty admitted, {p['refused_legitimate']} legitimate refused")
    foot = top + len(order) * row_h + 6
    body.append(text(20, foot, "Constructed fixture by one author; predictions registered before the run. Not a fault frequency or production rate.", 12, fill="#475569"))
    height = foot + 20
    return svg(x0 + 2 * (bar_w + 40) + 20, height, "Constructed detector portfolios: missed faults and refused legitimate output",
               "; ".join(desc_parts) + ". Constructed fixture, one author; not a production rate.", body)


def cell_state(cell):
    if cell["decision"] == "hold":
        return ("hold, valid files" if cell.get("coherent_input_held") else "hold"), "#e2e8f0"
    flags = [name for name in ("mixed", "misattributed", "stale") if cell.get(name)]
    if not flags:
        return "accept", "#d1fae5"
    colour = "#fecaca" if "mixed" in flags or "misattributed" in flags else "#fde68a"
    return "accept: " + ", ".join(flags), colour


def snapshot_figure(data):
    results = data["registered"]["results"]
    summary = data["registered"]["summary"]
    schedules = list(results)
    mechanisms = list(MECHANISM_LABELS)
    x0, col_w, top, row_h = 230, 232, 74, 34
    body = [
        text(20, 30, "Constructed two-file capture: decision for every registered schedule", 18, "bold"),
        text(20, 52, "Red: admitted mixed or misattributed input. Amber: admitted, stale at admission. Grey: held.", 13, fill="#475569"),
    ]
    for j, m in enumerate(mechanisms):
        body.append(text(x0 + j * col_w + col_w / 2, top - 6, MECHANISM_LABELS[m], 13, "bold", "middle"))
    desc_rows = []
    for i, s in enumerate(schedules):
        y = top + i * row_h
        body.append(text(20, y + 21, s.split("-", 1)[0] + " " + s.split("-", 1)[1].replace("-", " "), 13))
        row = []
        for j, m in enumerate(mechanisms):
            label, colour = cell_state(results[s][m])
            x = x0 + j * col_w
            body.append(f'<rect x="{x + 2}" y="{y + 2}" width="{col_w - 4}" height="{row_h - 4}" fill="{colour}"/>')
            body.append(text(x + col_w / 2, y + 21, label, 11, anchor="middle"))
            row.append(f"{MECHANISM_LABELS[m]} {label}")
        desc_rows.append(f"{s}: " + "; ".join(row))
    y = top + len(schedules) * row_h + 24
    body.append(text(20, y, "Totals (accepted / mixed / misattributed / stale / valid input held):", 13, "bold"))
    for j, m in enumerate(mechanisms):
        t = summary[m]
        value = f"{t['accepted']} / {t['mixed']} / {t['misattributed']} / {t['stale']} / {t['coherent_input_held']}"
        body.append(text(x0 + j * col_w + col_w / 2, y + 22, value, 13, anchor="middle"))
    foot = y + 50
    body.append(text(20, foot, "Deterministic schedules, no real concurrency; one author wrote fixture, oracle and predictions.", 12, fill="#475569"))
    return svg(x0 + len(mechanisms) * col_w + 20, foot + 18,
               "Constructed two-file capture outcomes by schedule and mechanism",
               " | ".join(desc_rows) + ". Constructed, deterministic, no real concurrency.", body)


def load_results(name):
    # Names under data/ are figure inputs kept beside the figures; all others are experiment results.
    raw = (HERE / name if name.startswith("data/") else RESULTS / name).read_text()
    return json.loads(raw) if name.endswith(".json") else raw


def module_figures(reserved):
    sys.modules.setdefault("build_experiment_figures", sys.modules[__name__])
    found = {}
    for path in sorted(HERE.glob("fig_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for output, (results, builder) in module.FIGURES.items():
            if HERE / output in found or HERE / output in reserved:
                raise SystemExit(f"duplicate figure {output} in {path.name}")
            found[HERE / output] = builder(load_results(results))
    return found


def main(argv):
    outputs = {
        HERE / "01-detector-overlap.svg": detector_figure(load_results("detector-overlap.json")),
        HERE / "03-snapshot-coherence.svg": snapshot_figure(load_results("snapshot-coherence.json")),
    }
    outputs.update(module_figures(set(outputs)))
    if "--check" in argv:
        stale = [p.name for p, body in outputs.items() if not p.exists() or p.read_text() != body]
        print("figures current" if not stale else "figures differ from raw output: " + ", ".join(stale))
        return 1 if stale else 0
    for path, body in outputs.items():
        path.write_text(body)
        print("wrote", path.name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
