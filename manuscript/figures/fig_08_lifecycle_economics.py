"""Chapter 8 figure: the R11 reuse sensitivity sweep.

Reads proofs/results/lifecycle-economics-sweep.csv (written by
`python proofs/lifecycle_economics.py --sweep`) and plots reuse minus full cost
per change against hit rate, one line per detector cost. Every plotted value,
tick value and break-even label is computed from the CSV; only titles, axis
labels and explanatory wording are typed in.
"""
from build_experiment_figures import svg, text

# Categorical slots 1-3 of the validated reference palette, in fixed order; each
# line also has its own dash pattern and a direct label, so identity is not colour alone.
SERIES = (("#257de0", ""), ("#f47230", "8 5"), ("#00b894", "2 4"))
MUTED = "#475569"


def parse(raw):
    lines = raw.strip().splitlines()
    header = lines[0].split(",")
    rows = [dict(zip(header, line.split(","))) for line in lines[1:]]
    by_cost = {}
    for r in rows:
        by_cost.setdefault(int(r["c"]), []).append(
            (float(r["h"]), float(r["reuse_minus_full"]), float(r["full_per_change"]), float(r["reuse_per_change"]),
             r["h"], r["reuse_minus_full"]))
    for points in by_cost.values():
        points.sort()
    return by_cost


def break_even(points):
    zero = [p for p in points if p[1] == 0]
    if zero:
        return zero[0]
    return None


def sweep_figure(raw):
    by_cost = parse(raw)
    costs = sorted(by_cost, reverse=True)
    values = [p[1] for pts in by_cost.values() for p in pts]
    hs = [p[0] for pts in by_cost.values() for p in pts]
    step = 10
    y_lo = step * (min(values) // step)
    y_hi = step * -(-max(values) // step)
    h_lo, h_hi = min(hs), max(hs)

    left, top, width, height = 90, 96, 470, 300
    def px(h):
        return round(left + (h - h_lo) / (h_hi - h_lo) * width, 1)
    def py(v):
        return round(top + (y_hi - v) / (y_hi - y_lo) * height, 1)

    body = [
        text(20, 30, "Constructed reuse model: reuse minus full cost per change, by hit rate", 18, "bold"),
        text(20, 52, "Stipulated units, one author's constructed model. Below zero, reuse costs less per change;", 13, fill=MUTED),
        text(20, 70, "above zero, it costs more. Validation, storage and maintenance costs are held fixed.", 13, fill=MUTED),
    ]
    # Grid and y ticks.
    tick = y_lo
    while tick <= y_hi:
        y = py(tick)
        stroke = "#94a3b8" if tick == 0 else "#e2e8f0"
        body.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + width}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>')
        body.append(text(left - 8, round(y + 4, 1), f"{tick:g}", 12, anchor="end", fill=MUTED))
        tick += step
    body.append(text(left + 6, round(py(0) - 6, 1), "reuse = full", 12, fill=MUTED))
    # X ticks at every fifth sweep point of the first series.
    first = by_cost[costs[0]]
    for i, p in enumerate(first):
        if i % 5 == 0 or i == len(first) - 1:
            x = px(p[0])
            body.append(f'<line x1="{x:.1f}" y1="{top + height}" x2="{x:.1f}" y2="{top + height + 5}" stroke="{MUTED}"/>')
            body.append(text(x, top + height + 20, p[4], 12, anchor="middle", fill=MUTED))
    body.append(text(left + width / 2, top + height + 42, "Hit rate h (share of obligations served by valid reused evidence)", 13, anchor="middle"))
    body.append(f'<text x="24" y="{top + height / 2}" font-size="13" fill="#172033" text-anchor="middle" '
                f'transform="rotate(-90 24 {top + height / 2})">Reuse minus full, units per change</text>')

    desc = []
    for (colour, dash), c in zip(SERIES, costs):
        pts = by_cost[c]
        path = " ".join(f"{px(p[0]):.1f},{py(p[1]):.1f}" for p in pts)
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        body.append(f'<polyline points="{path}" fill="none" stroke="{colour}" stroke-width="2"{dash_attr}/>')
        end = pts[-1]
        full = end[2]
        be = break_even(pts)
        if be is not None:
            body.append(f'<circle cx="{px(be[0]):.1f}" cy="{py(0):.1f}" r="5" fill="{colour}" stroke="white" stroke-width="2"/>')
            verdict = f"break-even at h = {be[4]}"
        elif all(p[1] > 0 for p in pts):
            verdict = "reuse costs more at every h"
        elif all(p[1] < 0 for p in pts):
            verdict = "reuse costs less at every h"
        else:
            verdict = "sign changes between sweep points"
        label_y = py(end[1])
        body.append(text(left + width + 10, round(label_y - 2, 1), f"detector cost {c}", 13, "bold"))
        body.append(text(left + width + 10, round(label_y + 14, 1), f"full {full:g} per change; {verdict}", 12, fill=MUTED))
        desc.append(f"detector cost {c}: full {full:g} per change; reuse minus full runs from {pts[0][5]} at h = {pts[0][4]} "
                    f"to {end[5]} at h = {end[4]}; {verdict}")
    foot = top + height + 72
    body.append(text(20, foot, "Constructed model by one author; stipulated units, not prices, invoices, measured hit rates or savings.", 12, fill=MUTED))
    body.append(text(20, foot + 18, "Source: proofs/results/lifecycle-economics-sweep.csv (python proofs/lifecycle_economics.py --sweep).", 12, fill=MUTED))
    return svg(left + width + 290, foot + 34,
               "Constructed reuse model: reuse minus full cost per change against hit rate",
               "Line chart from the R11 sensitivity sweep. " + "; ".join(desc)
               + ". Constructed model, stipulated units; not prices, invoices or savings.", body)


FIGURES = {"08-lifecycle-economics.svg": ("lifecycle-economics-sweep.csv", sweep_figure)}
