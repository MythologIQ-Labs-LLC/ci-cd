"""Chapter 9 figure: the receiver-authority fixture, case by case.

Reads proofs/results/receiver-authority.json. For each of the registered cases it
shows, for the producer-only design (P) and the revalidating receiver (R), what was
reported at each step and what a read-only readback found at the receiver, coloured
by the module's own correctness judgement. Every disposition, effect row, count and
total is taken from that file; only the case descriptions, column headings and title
are written here, and the descriptions must cover exactly the cases in the file.
"""
from build_experiment_figures import svg, text

# Short descriptions of the registered situations (issue 17 pre-registration).
CASE_LABELS = {
    "G1": "valid approval",
    "G2": "no approval",
    "G3": "registered issuer, wrong key",
    "G4": "expired between decision and effect",
    "G5": "policy changed after the decision",
    "G6": "ABA policy: newer generation, same text",
    "G7": "target swapped in transit",
    "G8": "revoked between decision and effect",
    "G9": "approval replayed for a new effect id",
    "G10": "identical retry",
    "G11": "same effect id, different payload",
    "G12": "unknown issuer",
    "G13": "malformed epoch, unknown action",
    "G14": "audit write fails its constraint",
    "G15": "label \"owner\", no approval",
}
COLUMNS = (("P", "Producer-only: receiver applies as handed"), ("R", "Receiver rechecks at effect time"))
RIGHT, WRONG = "#d1fae5", "#fecaca"


def effects(rows):
    if not rows:
        return "read back: no effect"
    return "read back: " + "; ".join(f"{e}→{t} “{p}”" for e, t, p in rows)


def receiver_authority_figure(data):
    cases = data["cases"]
    if set(cases) != set(CASE_LABELS):
        raise SystemExit("receiver-authority.json cases differ from the figure's case descriptions")
    order = sorted(cases, key=lambda c: int(c[1:]))
    x_label, col_w, top, row_h = 20, 490, 96, 40
    x0 = 340
    body = [
        text(20, 30, "Constructed receiver: the same requests, two designs, judged by readback", 18, "bold"),
        text(20, 52, "Each cell: what was reported at each step, then what the read-only readback found at the receiver.",
             13, fill="#475569"),
        text(20, 70, "Green: judged correct by the experiment (R: registered steps and readback; P: right readback, and an effect "
             "claimed only if one landed). Red: wrong.",
             13, fill="#475569"),
    ]
    for j, (_, heading) in enumerate(COLUMNS):
        body.append(text(x0 + j * col_w + col_w / 2, top - 8, heading, 13, "bold", "middle"))
    desc_rows = []
    for i, case in enumerate(order):
        y = top + i * row_h
        body.append(text(x_label, y + 16, case, 13, "bold"))
        body.append(text(x_label + 42, y + 16, CASE_LABELS[case], 12))
        if case in data.get("registration_errors", {}):
            body.append(text(x_label + 42, y + 31, "registration error recorded for P", 11, fill="#475569"))
        row = []
        for j, (arch, _) in enumerate(COLUMNS):
            cell = cases[case][arch]
            x = x0 + j * col_w
            body.append(f'<rect x="{x + 2}" y="{y + 1}" width="{col_w - 4}" height="{row_h - 3}" '
                        f'fill="{RIGHT if cell["correct"] else WRONG}"/>')
            reported = ", then ".join(s["reported"] for s in cell["steps"])
            body.append(text(x + 8, y + 16, f"reported: {reported}", 11))
            body.append(text(x + 8, y + 31, f"{effects(cell['readback'])} \u00b7 audit rows {cell['audit_rows']}", 11))
            row.append(f"{arch} reported {reported}; {effects(cell['readback'])}; "
                       f"{'matches' if cell['correct'] else 'wrong'}")
        desc_rows.append(f"{case} {CASE_LABELS[case]}: " + "; ".join(row))
    summary = data["summary"]
    y = top + len(order) * row_h + 22
    p_wrong = summary["P_wrong"]
    body.append(text(20, y, f"Receiver rechecks: {summary['R_correct']} of {len(order)} match.  "
                            f"Producer-only: wrong on {len(p_wrong)} of {len(order)} ({', '.join(p_wrong)}).", 13, "bold"))
    foot = y + 22
    body.append(text(20, foot, "Constructed local fixture by one author: disposable SQLite receiver, synthetic demo keys and "
                               "principal labels, virtual clock.", 12, fill="#475569"))
    body.append(text(20, foot + 17, "No runtime identity is authenticated and no platform's native enforcement is shown. "
                                    "Not a production rate.", 12, fill="#475569"))
    return svg(x0 + len(COLUMNS) * col_w + 20, foot + 34,
               "Constructed receiver-authority fixture: producer-only versus receiver recheck, by case",
               " | ".join(desc_rows) + f". Totals: receiver recheck {summary['R_correct']} of {len(order)} match; "
               f"producer-only wrong on {len(p_wrong)}. Constructed local fixture with synthetic keys and labels; "
               "not native platform enforcement and not a production rate.", body)


FIGURES = {"09-receiver-authority.svg": ("receiver-authority.json", receiver_authority_figure)}
