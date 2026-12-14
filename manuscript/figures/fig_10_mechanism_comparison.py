"""Chapter 10 figure: test-selection mechanisms judged on matched changes.

Reads proofs/results/mechanism-comparison.json. For every mechanism and change the
grid shows how many test files the mechanism selected and whether it caught, missed
or had nothing to catch; the bar shows the registered cost of each eligible
mechanism. Every number, change name, file name and verdict comes from the results.
"""
from build_experiment_figures import svg, text

LABELS = {
    "F": "Full suite (incumbent)",
    "P": "Path routing",
    "IN": "Import graph, naive",
    "IG": "Import graph, guarded",
    "CN": "Coverage map, naive",
    "CG": "Coverage map, guarded",
}
CAUGHT, MISSED, NOTHING = "#d1fae5", "#fecaca", "#eef1f4"
GREY = "#475569"


def mechanism_figure(data):
    ev = data["evaluation"]
    changes = data["observations"]["changes"]
    order = list(changes)
    mechanisms = list(LABELS)
    k = ev["stipulated_k"]
    traces = len(data["observations"]["coverage"])
    costs = {m: int(ev["cost"][m]) for m in mechanisms}
    scale = max(costs[m] for m in ev["eligible"])
    x0, cell, top, row_h = 210, 54, 104, 40
    bx = x0 + len(order) * cell + 24
    bar_w = 230
    body = [
        text(20, 30, "Constructed test-selection comparison: nine changes, one oracle", 18, "bold"),
        text(20, 52, "Cell: test files selected. Green: caught a fault the full suite detects. "
             "Red: missed it. Grey: the full suite detects nothing.", 13, fill=GREY),
        text(bx, top - 26, "Cost of eligible mechanisms", 13, "bold"),
        text(bx, top - 10, f"untraced run 1, traced run {k} (stipulated)", 12, fill=GREY),
    ]
    for j, c in enumerate(order):
        x = x0 + j * cell + cell / 2
        body.append(text(x, top - 26, c, 13, "bold", "middle"))
        edited = changes[c]["edited"][0].rsplit("/", 1)[-1]
        body.append(text(x, top - 10, edited.split(".")[0], 10, anchor="middle", fill=GREY))
    desc = []
    for i, m in enumerate(mechanisms):
        y = top + i * row_h
        winner = m in ev["winner"]
        body.append(text(20, y + 24, LABELS[m], 14, "bold" if winner else None))
        for j, c in enumerate(order):
            row = changes[c]
            picked = row["selected"][m]
            if not row["fails"]:
                colour = NOTHING
            elif set(picked) & set(row["fails"]):
                colour = CAUGHT
            else:
                colour = MISSED
            x = x0 + j * cell
            body.append(f'<rect x="{x + 2}" y="{y + 4}" width="{cell - 4}" height="{row_h - 8}" fill="{colour}"/>')
            body.append(text(x + cell / 2, y + 25, str(len(picked)), 13, anchor="middle"))
        runs, cost = ev["runs"][m], costs[m]
        if m in ev["eligible"]:
            width = round(bar_w * cost / scale)
            fill = "#1f6f8b" if winner else "#94a3b8"
            body.append(f'<rect x="{bx}" y="{y + 8}" width="{bar_w}" height="22" fill="#eef1f4"/>')
            body.append(f'<rect x="{bx}" y="{y + 8}" width="{width}" height="22" fill="{fill}"/>')
            if m in ("CN", "CG"):
                note = f"{cost} = ({runs} + {traces} baseline) x {k}"
            else:
                note = f"{cost} = {runs} runs"
            if winner:
                note += ", winner"
            body.append(text(bx + bar_w + 8, y + 24, note, 12, "bold" if winner else None))
            desc.append(f"{LABELS[m]}: {runs} test-file runs, no misses, cost {cost}" + (", winner" if winner else ""))
        else:
            missed = ", ".join(ev["misses"][m])
            body.append(text(bx, y + 24, f"ineligible: misses {missed} ({runs} runs)", 13, fill="#b4532a"))
            desc.append(f"{LABELS[m]}: {runs} test-file runs, misses {missed}, ineligible")
    y = top + len(mechanisms) * row_h + 22
    escapes = ", ".join(ev["escapes_all"])
    body.append(text(20, y, f"{escapes}: a planted fault that no test detects escapes every mechanism, "
                     f"the full suite included. Guarded coverage ties the winner at k = {ev['break_even_k']}, wins only below it.",
                     12, fill=GREY))
    unassessed = "; ".join(sorted(ev["not_assessed"]))
    body.append(text(20, y + 18, f"NOT_ASSESSED, not scored: {unassessed}.", 12, fill=GREY))
    body.append(text(20, y + 36, "Constructed package by one author; adjudication not independent. "
                     "Costs are stipulated units, not measured time or billing.", 12, fill=GREY))
    width = bx + bar_w + 230
    return svg(width, y + 52, "Constructed test-selection mechanisms: selections, misses and stipulated cost",
               "; ".join(desc) + f". {escapes} escapes every mechanism. NOT_ASSESSED and not scored: {unassessed}. "
               "Constructed fixture, one author; costs are stipulated units.", body)


FIGURES = {"10-mechanism-comparison.svg": ("mechanism-comparison.json", mechanism_figure)}
