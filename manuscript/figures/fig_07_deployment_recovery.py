"""Figure for Chapter 7: outcome ladder per case, read back from the target.

Reads proofs/results/deployment-recovery.json (the retained output of
proofs/deployment_recovery.py). Every case label, job status, outcome cell,
disposition and readback count below is computed from that file.
"""
from build_experiment_figures import svg, text

LADDER = ("delivered", "deployed", "observed", "recovered")
YES, NO, NA, CONFLICT, PLAIN = "#d1fae5", "#f1f5f9", "#ffffff", "#fde68a", "#eef1f4"


def case_label(row):
    """Case id, migration kind and the versions routed, taken from the recorded actions."""
    migration = next(a.split()[1] for a in row["actions"] if a.startswith("migrate "))
    routed = []
    for action in row["actions"]:
        if action.startswith("route "):
            version = action.split()[1]
            if version not in routed:
                routed.append(version)
    label = f"{row['case']}  {migration}; {', '.join(routed)}"
    if any("prior artifact missing" in a for a in row["actions"]):
        label += " (no prior artifact)"
    if "restore snapshot" in row["actions"]:
        label += " + restore"
    return label


def green_job_contradicted(row):
    """A job exited 0 but the readback does not show the outcome that job stood for."""
    jobs = row["jobs"]
    if jobs.get("rollback") == 0 and row.get("recovered") is False:
        return True
    return jobs.get("deploy") == 0 and "rollback" not in jobs and not row["deployed"]


def deployment_recovery_figure(data):
    rows = data["rows"]
    label_w, job_w, cell_w, disp_w, count_w = 290, 150, 86, 250, 150
    x_job = 20 + label_w
    x_cells = x_job + job_w
    x_disp = x_cells + len(LADDER) * cell_w + 10
    x_count = x_disp + disp_w
    top, row_h = 104, 34
    body = [
        text(20, 30, "Constructed rollout fixture: job exit status against target readback, per case", 18, "bold"),
        text(20, 52, "Green cells: readback shows the outcome. Amber: a job exited 0 but readback contradicts it. "
                     "Blank: not attempted.", 13, fill="#475569"),
        text(20, top - 12, "Case: migration; versions routed", 13, "bold"),
        text(x_job + job_w / 2, top - 12, "Job exit codes", 13, "bold", "middle"),
        text(x_disp, top - 12, "Recorded disposition", 13, "bold"),
        text(x_count, top - 12, "Rows / sum (corrupt)", 13, "bold"),
    ]
    for j, name in enumerate(LADDER):
        body.append(text(x_cells + j * cell_w + cell_w / 2, top - 12, name, 13, "bold", "middle"))
    desc = []
    for i, row in enumerate(rows):
        y = top + i * row_h
        back = row["readback"]
        body.append(text(20, y + 21, case_label(row), 12))
        jobs = ", ".join(f"{name} {code}" for name, code in row["jobs"].items())
        colour = CONFLICT if green_job_contradicted(row) else PLAIN
        body.append(f'<rect x="{x_job + 2}" y="{y + 2}" width="{job_w - 4}" height="{row_h - 4}" fill="{colour}"/>')
        body.append(text(x_job + job_w / 2, y + 21, jobs, 12, anchor="middle"))
        cells = []
        for j, name in enumerate(LADDER):
            value = row.get(name)
            fill, word = (NA, "") if value is None else ((YES, "yes") if value else (NO, "no"))
            x = x_cells + j * cell_w
            body.append(f'<rect x="{x + 2}" y="{y + 2}" width="{cell_w - 4}" height="{row_h - 4}" fill="{fill}" '
                        f'stroke="#cbd5e1"/>')
            if word:
                body.append(text(x + cell_w / 2, y + 21, word, 12, anchor="middle"))
                cells.append(f"{name} {word}")
        disposition = row["disposition"]
        if "lost_legitimate_writes" in row:
            disposition += f"; {row['lost_legitimate_writes']} writes lost"
        body.append(text(x_disp, y + 21, disposition, 12))
        counts = f"{back['rows']} / {back['sum']}" + (f" ({back['corrupt']})" if back["corrupt"] else "")
        body.append(text(x_count, y + 21, counts, 12))
        desc.append(f"{case_label(row)}: jobs {jobs}; {', '.join(cells)}; {disposition}; readback {counts}"
                    + ("; a green job is contradicted by readback" if green_job_contradicted(row) else ""))
    foot = top + len(rows) * row_h + 22
    body.append(text(20, foot, "Disposable local SQLite file; constructed versions, faults and arrivals; one author. "
                               "No platform, network or secret; recovery not timed.",
                     12, fill="#475569"))
    return svg(x_count + count_w, foot + 18,
               "Constructed rollout fixture: job exit status against target readback",
               " | ".join(desc) + ". Constructed local fixture; not a production deployment or recovery time.", body)


FIGURES = {"07-deployment-recovery.svg": ("deployment-recovery.json", deployment_recovery_figure)}
