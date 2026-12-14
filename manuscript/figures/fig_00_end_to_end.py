"""Figure for the end-to-end example (R14): the stages each change reached and what the target served after.

Reads proofs/results/end-to-end.json. Rows, stage columns, cell states, dispositions and
versions all come from that file; only the title, legend and footnote are typed here.
"""
from build_experiment_figures import svg, text

PASSED, STOPPED, RECOVERY, EMPTY = "#d1fae5", "#fecaca", "#dbeafe", "#f1f5f9"


def stage_states(case):
    """Colour each reached stage from the recorded outcome alone.

    A case whose target changed release passed every stage it reached. Otherwise the case
    stopped at its last stage, or, when it rolled back, at the stage before the rollback;
    the rollback and any stage after it form the recovery path."""
    stages = case["stages"]
    if case["after_release_changed"]:
        return [PASSED] * len(stages)
    if "rollback" in stages:
        stop = stages.index("rollback") - 1
        return [PASSED] * stop + [STOPPED] + [RECOVERY] * (len(stages) - stop - 1)
    return [PASSED] * (len(stages) - 1) + [STOPPED]


def end_to_end_figure(data):
    cases = data["cases"]
    columns = max((c["stages"] for c in cases.values()), key=len)
    x0, col_w, top, row_h = 250, 86, 112, 58
    right = x0 + len(columns) * col_w + 16
    width = right + 330
    body = [
        text(20, 30, "Constructed end-to-end example: how far each change got, and what the target served after", 17, "bold"),
        text(20, 54, f"Every case starts from a target serving version {' or '.join(sorted({c['before']['version'] for c in cases.values()}))}. "
                     f"Readback runs the probe {data['probe']} and expects total {data['probe_total']} "
                     f"and interface {data['accepted_interface']}.", 13, fill="#475569"),
        f'<rect x="20" y="66" width="14" height="14" fill="{PASSED}"/>', text(40, 78, "stage passed", 12),
        f'<rect x="140" y="66" width="14" height="14" fill="{STOPPED}"/>', text(160, 78, "stage that stopped the change", 12),
        f'<rect x="360" y="66" width="14" height="14" fill="{RECOVERY}"/>', text(380, 78, "rollback and its readback", 12),
        text(right, top - 10, "Disposition / target serves after", 13, "bold"),
    ]
    for j, stage in enumerate(columns):
        body.append(text(x0 + j * col_w + col_w / 2, top - 10, f"{j + 1}. {stage}", 12, "bold", "middle"))
    desc = []
    for i, (name, case) in enumerate(sorted(cases.items())):
        y = top + i * row_h
        body.append(text(20, y + 18, name, 14, "bold"))
        body.append(text(20, y + 36, case["change"], 12))
        states = stage_states(case)
        for j in range(len(columns)):
            x = x0 + j * col_w
            if j < len(case["stages"]):
                body.append(f'<rect x="{x + 2}" y="{y + 4}" width="{col_w - 4}" height="{row_h - 16}" fill="{states[j]}"/>')
                body.append(text(x + col_w / 2, y + 30, case["stages"][j], 12, anchor="middle"))
            else:
                body.append(f'<rect x="{x + 2}" y="{y + 4}" width="{col_w - 4}" height="{row_h - 16}" fill="{EMPTY}"/>')
        served = case["after"]["version"] if case["after"] else "nothing"
        body.append(text(right, y + 20, case["disposition"], 13))
        body.append(text(right, y + 38, f"serves {served}", 12, fill="#475569"))
        desc.append(f"{name} ({case['change']}): stages {', '.join(case['stages'])}; {case['disposition']}; "
                    f"target serves {served} after")
    foot = top + len(cases) * row_h + 14
    body.append(text(20, foot, "Constructed fixture by one author; a temporary directory and a pointer file stand in for an "
                               "environment.", 12, fill="#475569"))
    body.append(text(20, foot + 18, "No provider deployment feature, timing or production rate is shown.", 12, fill="#475569"))
    return svg(width, foot + 36, "Constructed end-to-end example: stages reached and target state for four changes",
               "; ".join(desc) + ". Constructed, local, disposable; not a production pipeline.", body)


FIGURES = {"00-end-to-end.svg": ("end-to-end.json", end_to_end_figure)}
