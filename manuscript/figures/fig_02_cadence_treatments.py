"""Chapter 2 figure: constructed cadence treatments (R05, issue #10).

Reads proofs/results/cadence-treatments.json. For every registered cell it draws
each treatment's work, makespan and mean decision latency, shaded by whether the
retained comparison marks it favored (not dominated) or disfavored. Every number,
label and shade is taken from the results file.
"""
from build_experiment_figures import svg, text

FAVORED, DISFAVORED = "#d1fae5", "#eef1f4"


def _name(row):
    return row["treatment"] + ("/" + row["supersession"] if row["workload"] == "W5-supersession" else "")


def _label(workload):
    code, rest = workload.split("-", 1)
    return code + " " + rest.replace("-", " ")


def _latency(value):
    return f"{round(value, 3):g}"


def cadence_figure(data):
    cells = data["cells"]
    treatments = list(dict.fromkeys(r["treatment"] for c in cells for r in c["rows"]))
    capacities = sorted({c["capacity"] for c in cells})
    by_key = {(c["workload"], c["setup"], c["capacity"]): c for c in cells}
    lines = []  # (workload, setup, policy or None)
    for c in cells:
        policies = list(dict.fromkeys(r["supersession"] for r in c["rows"])) if c["workload"] == "W5-supersession" else [None]
        for p in policies:
            key = (c["workload"], c["setup"], p)
            if key not in lines:
                lines.append(key)

    x0, cell_w, gap, top, row_h = 290, 94, 18, 112, 36
    group_w = len(treatments) * cell_w
    width = x0 + len(capacities) * group_w + (len(capacities) - 1) * gap + 20
    body = [
        text(20, 30, "Constructed cadence treatments by cell (top: work / makespan; bottom: mean decision latency)", 18, "bold"),
        text(20, 52, "Green: favored (no other eligible treatment in the same cell is at least as good on work, makespan and mean latency"
             " and better on one).", 12, fill="#475569"),
        text(20, 68, "Grey: disfavored. Virtual minutes and execution units, not runner-minutes or billing."
             " d = discarded or cancelled work, already included in work.", 12, fill="#475569"),
    ]
    for g, cap in enumerate(capacities):
        gx = x0 + g * (group_w + gap)
        body.append(text(gx + group_w / 2, top - 26, f"capacity {cap}", 13, "bold", "middle"))
        for j, t in enumerate(treatments):
            body.append(text(gx + j * cell_w + cell_w / 2, top - 8, t, 12, "bold", "middle"))

    desc = []
    marked = False
    previous = None
    for i, (w, s, p) in enumerate(lines):
        y = top + i * row_h
        if previous is not None and previous != w:
            body.append(f'<line x1="20" y1="{y}" x2="{width - 20}" y2="{y}" stroke="#94a3b8" stroke-width="1"/>')
        previous = w
        label = f"{_label(w)}, setup {s}" + (f", {p}" if p else "")
        body.append(text(20, y + 22, label, 12))
        for g, cap in enumerate(capacities):
            cell = by_key[(w, s, cap)]
            most = max(r["delivered"] for r in cell["rows"])
            gx = x0 + g * (group_w + gap)
            favored = []
            for j, t in enumerate(treatments):
                row = next(r for r in cell["rows"] if r["treatment"] == t and (p is None or r["supersession"] == p))
                status = cell["comparison"][_name(row)]["status"]
                x = gx + j * cell_w
                body.append(f'<rect x="{x + 2}" y="{y + 2}" width="{cell_w - 4}" height="{row_h - 4}" '
                            f'fill="{FAVORED if status == "favored" else DISFAVORED}"/>')
                star = "*" if row["delivered"] < most else ""
                body.append(text(x + cell_w / 2, y + 16, f"{row['work']} / {row['makespan']}{star}", 12, anchor="middle"))
                second = _latency(row["mean_latency"]) + (f" · d{row['discarded_work']}" if row["discarded_work"] else "")
                body.append(text(x + cell_w / 2, y + 30, second, 11, anchor="middle", fill="#334155"))
                marked = marked or bool(star)
                if status == "favored":
                    favored.append(t)
            desc.append(f"{label}, capacity {cap}: favored " + ", ".join(favored) if favored else
                        f"{label}, capacity {cap}: none favored")
    foot = top + len(lines) * row_h + 22
    notes = [
        "Serial and batch treatments use one slot at either capacity; only speculative uses the extra slots.",
        "W5 rows: keep and cancel policies are compared together within each setup and capacity cell."
        " Latency shown to at most three decimals.",
    ]
    if marked:
        notes.append("* delivered fewer revisions than another row of the same cell (a revision was superseded instead).")
    notes.append(f"Constructed deterministic fixture by one author; {len(cells)} cells, "
                 f"{data['obligation_violations']} obligation violations. Not a measurement of any real merge queue.")
    for k, note in enumerate(notes):
        body.append(text(20, foot + k * 18, note, 12, fill="#475569"))
    height = foot + len(notes) * 18 + 4
    return svg(width, height,
               "Constructed qualification cadence treatments: favored and disfavored per cell",
               "; ".join(desc) + ". Constructed virtual time and execution units; not billing, not a measured queue.", body)


FIGURES = {"02-cadence-treatments.svg": ("cadence-treatments.json", cadence_figure)}
