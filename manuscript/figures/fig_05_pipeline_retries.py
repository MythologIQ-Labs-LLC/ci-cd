"""Chapter 5 figure: outcome grid for the constructed pipeline-retry roster.

Every cell is computed from proofs/results/pipeline-retries.json: the outcome,
the findings, the retried jobs (counted from each row's trace) and the elapsed
virtual minutes on both routes. Only titles, axis labels and the legend are typed.
"""
from build_experiment_figures import svg, text

OUTCOME_LABELS = {
    "delivered": "delivered",
    "rejected": "rejected",
    "held": "held for review",
    "unacknowledged-effect": "effect, no acknowledgement",
    "not-delivered": "not delivered",
}
CORRECT, MASKED, LOST, HELD = "#d1fae5", "#fecaca", "#fde68a", "#e2e8f0"


def scenario_label(name):
    code, rest = name.split("-", 1)
    return f"{code} {rest.replace('-', ' ')}"


def colour(row):
    if row["outcome"] == "held":
        return HELD
    if row["false_success"]:
        return MASKED
    if not row["defective"] and row["outcome"] != "delivered":
        return LOST
    return CORRECT


def finding(row):
    parts = []
    if row["false_success"]:
        parts.append("false success")
    if row["false_failure"]:
        parts.append("false failure")
    if row["duplicate_effects"]:
        parts.append(f"{row['effects']} effects ({row['duplicate_effects']} duplicate)")
    return ", ".join(parts)


def retries(row):
    counts = {}
    for event in row["trace"]:
        if event["event"] == "retry":
            counts[event["job"]] = counts.get(event["job"], 0) + 1
    if not counts:
        return "no retry"
    return "retried " + ", ".join(f"{job} x{n}" for job, n in counts.items())


def script(rows):
    """Non-success attempt outcomes per job, read from the row with most attempts."""
    row = max(rows, key=lambda r: r["attempts"])
    seen = {}
    for event in row["trace"]:
        if event["event"] == "end":
            seen.setdefault(event["job"], []).append(event["outcome"])
    parts = []
    for job, outcomes in seen.items():
        if all(o == "success" for o in outcomes):
            continue
        runs, last = [], None
        for o in outcomes:
            if runs and o == last:
                runs[-1][1] += 1
            else:
                runs.append([o, 1])
            last = o
        parts.append(job + ": " + ", ".join(o if n == 1 else f"{o} x{n}" for o, n in runs))
    return "; ".join(parts) or "every attempt succeeds"


def pipeline_figure(data):
    rows = data["rows"]
    scenarios = list(dict.fromkeys(r["scenario"] for r in rows))
    policies = list(dict.fromkeys(r["policy"] for r in rows))
    routes = list(dict.fromkeys(r["route"] for r in rows))
    first, second = routes[0], routes[1]
    cell = {(r["scenario"], r["policy"], r["route"]): r for r in rows}
    label_w, col_w, top, row_h = 250, 214, 124, 82
    width = label_w + len(policies) * col_w + 20
    body = [
        text(20, 30, f"Constructed pipeline: {len(scenarios)} scripted scenarios x {len(policies)} retry policies x {len(routes)} routes ({len(rows)} rows)", 18, "bold"),
        text(20, 52, "Cell colour is the outcome. Green: clean change delivered or defect rejected. Red: defect delivered.", 13, fill="#475569"),
        text(20, 70, "Amber: clean change not delivered. Grey: held for review. Dark outline: a duplicate effect was written.", 13, fill="#475569"),
        text(20, 88, f"Last line: elapsed virtual minutes on the {first} / {second} route, then runner-minutes (equal on both routes where shown once).", 13, fill="#475569"),
    ]
    for j, p in enumerate(policies):
        body.append(text(label_w + j * col_w + col_w / 2, top - 10, p, 13, "bold", "middle"))
    desc = []
    for i, s in enumerate(scenarios):
        y = top + i * row_h
        mine = [r for r in rows if r["scenario"] == s]
        body.append(text(20, y + 22, scenario_label(s), 14, "bold"))
        body.append(text(20, y + 40, "defective change" if mine[0]["defective"] else "clean change", 12, fill="#475569"))
        body.append(text(20, y + 58, script(mine), 11, fill="#475569"))
        row_desc = []
        for j, p in enumerate(policies):
            a, b = cell[(s, p, first)], cell[(s, p, second)]
            x = label_w + j * col_w
            stroke = ' stroke="#7f1d1d" stroke-width="3"' if a["duplicate_effects"] else ""
            body.append(f'<rect x="{x + 3}" y="{y + 3}" width="{col_w - 6}" height="{row_h - 6}" fill="{colour(a)}"{stroke}/>')
            outcome = OUTCOME_LABELS[a["outcome"]]
            if (b["outcome"], b["effects"]) != (a["outcome"], a["effects"]):
                outcome += f"; {second}: {OUTCOME_LABELS[b['outcome']]}"
            occupancy = str(a["occupancy"]) if a["occupancy"] == b["occupancy"] else f"{a['occupancy']} / {b['occupancy']}"
            lines = [
                (outcome, "bold"),
                (finding(a), None),
                (retries(a), None),
                (f"elapsed {a['makespan']} / {b['makespan']}, {occupancy} runner-min", None),
            ]
            for k, (value, weight) in enumerate(lines):
                if value:
                    body.append(text(x + 10, y + 20 + k * 16, value, 11, weight))
            row_desc.append(f"{p}: {outcome}" + (f", {finding(a)}" if finding(a) else "")
                            + f", {retries(a)}, elapsed {a['makespan']}/{b['makespan']}, {occupancy} runner-minutes")
        desc.append(f"{scenario_label(s)} ({'defective' if mine[0]['defective'] else 'clean'}): " + "; ".join(row_desc))
    y = top + len(scenarios) * row_h + 26
    clean_total = sum(1 for s in scenarios if not cell[(s, policies[0], first)]["defective"])
    body.append(text(20, y, f"Totals, {first} route", 13, "bold"))
    body.append(text(20, y + 18, f"over {len(scenarios)} scenarios, {clean_total} of them clean", 12, fill="#475569"))
    totals = data["parallel_summary"] if first == "parallel" else {}
    for j, p in enumerate(policies):
        t = totals.get(p)
        if not t:
            continue
        x = label_w + j * col_w + 10
        body.append(text(x, y, f"clean delivered {t['delivered_clean']} of {clean_total}", 11))
        body.append(text(x, y + 16, f"false success {t['false_success']}, held {t['held']}", 11))
        body.append(text(x, y + 32, f"duplicates {t['duplicate_effects']}, {t['occupancy']} runner-min", 11))
        desc.append(f"{p} totals: {t['delivered_clean']} of {clean_total} clean delivered, {t['false_success']} false success, "
                    f"{t['held']} held, {t['duplicate_effects']} duplicate effects, {t['occupancy']} runner-minutes")
    foot = y + 62
    body.append(text(20, foot, f"Scripted outcomes and virtual minutes, not observed failure rates or runner times; {data['invariant_violations']} invariant violations. One author; cells pre-registered.", 12, fill="#475569"))
    return svg(width, foot + 18, "Constructed pipeline retries: outcome, retries and elapsed time by scenario and policy",
               f"Outcome of each scenario and retry policy on the {first} route; elapsed virtual minutes given as {first}/{second}. | "
               + " | ".join(desc) + ". Constructed fixture with scripted outcomes and virtual minutes; not production data.", body)


FIGURES = {"05-pipeline-retries.svg": ("pipeline-retries.json", pipeline_figure)}
