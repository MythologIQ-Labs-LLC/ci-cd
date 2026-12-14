"""Figure for the Chapter 6 supply-chain trust supplement (R15, issue 20).

Reads proofs/results/artifact-trust.json and draws every consumer decision for
the twelve evidence cases under the four policies, coloured by how each decision
scores against the hand-written correct decision, with the retained totals.
Every case label, decision, reason, check result and total comes from the file;
only the column headings, title and notes are typed here.
"""
from build_experiment_figures import svg, text

MECHANISM_LABELS = {
    "M1": "M1 pinned digest",
    "M2": "M2 artifact MAC",
    "M3": "M3 provenance, no policy",
    "M4": "M4 provenance + policy",
}
WORD = {"A": "accept", "R": "reject"}
COLOURS = {"correct": "#d1fae5", "miss": "#fecaca", "false positive": "#fde68a", "unscored": "#e2e8f0"}


def score(correct, decision):
    if correct not in ("A", "R"):
        return "unscored"
    if correct == "R" and decision == "A":
        return "miss"
    if correct == "A" and decision == "R":
        return "false positive"
    return "correct"


def artifact_trust_figure(data):
    cases = sorted(data["cases"], key=lambda c: int(c[1:]))
    mechanisms = list(MECHANISM_LABELS)
    label_w, correct_w, check_w, col_w = 340, 92, 92, 200
    x_correct = 20 + label_w
    x_check = x_correct + correct_w
    x0 = x_check + check_w
    top, row_h = 108, 40
    width = x0 + len(mechanisms) * col_w + 20
    body = [
        text(20, 30, "Constructed artifact-trust fixture: every consumer decision on twelve evidence cases", 18, "bold"),
        text(20, 52, "Green: decision equals the hand-written correct decision. Red: miss (accepted a case that should be "
             "rejected).", 13, fill="#475569"),
        text(20, 70, "Amber: false positive (rejected a legitimate release). Grey: unscored case. Second line in each cell: "
             "the policy's recorded reason.", 13, fill="#475569"),
        text(20, top - 8, "Case and evidence", 13, "bold"),
        text(x_correct + correct_w / 2, top - 8, "Correct", 13, "bold", "middle"),
        text(x_check + check_w / 2, top - 8, "Own test", 13, "bold", "middle"),
    ]
    for j, m in enumerate(mechanisms):
        body.append(text(x0 + j * col_w + col_w / 2, top - 8, MECHANISM_LABELS[m], 13, "bold", "middle"))
    recount = {m: {"miss": 0, "false positive": 0} for m in mechanisms}
    desc_rows = []
    for i, case in enumerate(cases):
        row = data["cases"][case]
        y = top + i * row_h
        if i % 2:
            body.append(f'<rect x="16" y="{y}" width="{x0 - 20}" height="{row_h}" fill="#f8fafc"/>')
        body.append(text(20, y + 25, f"{case} {row['evidence']}", 12))
        correct = row["correct"]
        body.append(text(x_correct + correct_w / 2, y + 25, WORD.get(correct, correct), 12, anchor="middle"))
        body.append(text(x_check + check_w / 2, y + 25, row["functional_check"], 12, anchor="middle",
                         fill="#b4532a" if row["functional_check"] == "fail" else "#172033"))
        cells = []
        for j, m in enumerate(mechanisms):
            cell = row["decisions"][m]
            kind = score(correct, cell["decision"])
            if kind in recount[m]:
                recount[m][kind] += 1
            x = x0 + j * col_w
            body.append(f'<rect x="{x + 2}" y="{y + 2}" width="{col_w - 4}" height="{row_h - 4}" fill="{COLOURS[kind]}"/>')
            body.append(text(x + col_w / 2, y + 17, WORD[cell["decision"]] + ("" if kind in ("correct", "unscored") else f" ({kind})"),
                             12, "bold", "middle"))
            body.append(text(x + col_w / 2, y + 32, cell["reason"], 10, anchor="middle", fill="#334155"))
            cells.append(f"{MECHANISM_LABELS[m]} {WORD[cell['decision']]} ({cell['reason']}, {kind})")
        desc_rows.append(f"{case} {row['evidence']}, correct {WORD.get(correct, correct)}, own functional test "
                         f"{row['functional_check']}: " + "; ".join(cells))
    totals = data["totals"]
    for m in mechanisms:
        if (recount[m]["miss"], recount[m]["false positive"]) != (totals[m]["misses"], totals[m]["false_positives"]):
            raise SystemExit(f"artifact-trust totals for {m} do not match the per-case decisions")
    y = top + len(cases) * row_h + 26
    body.append(text(20, y, "Scored totals over the eleven scored cases:", 13, "bold"))
    body.append(text(20, y + 20, "misses / false positives", 12, fill="#475569"))
    total_desc = []
    for j, m in enumerate(mechanisms):
        t = totals[m]
        body.append(text(x0 + j * col_w + col_w / 2, y + 10, f"{t['misses']} / {t['false_positives']}", 15, "bold", "middle"))
        total_desc.append(f"{MECHANISM_LABELS[m]} {t['misses']} misses and {t['false_positives']} false positives")
    foot = y + 46
    notes = []
    for case, err in sorted(data["registration_errors"].items()):
        notes.append(f"Registration error kept, not fitted: {case} registered {err['registered']}, observed "
                     f"{err['observed']} (M1 to M4).")
    for case in cases:
        row = data["cases"][case]
        accepted = [m for m in mechanisms if row["decisions"][m]["decision"] == "A"]
        if row["functional_check"] == "fail" and accepted:
            notes.append(f"{case} fails its own test yet {', '.join(accepted)} accept it.")
    body.append(text(20, foot, " ".join(notes), 12, fill="#475569"))
    body.append(text(20, foot + 18, "Constructed fixture by one author; HMAC-SHA256 with demo keys stands in for signatures. "
                     "Not a measured attack rate or a ranking of real tools.", 12, fill="#475569"))
    height = foot + 34
    return svg(width, height, "Constructed artifact-trust fixture: consumer decisions by case and policy",
               " | ".join(desc_rows) + ". Totals: " + "; ".join(total_desc) + ". " + " ".join(notes)
               + " Constructed fixture, one author, demo HMAC keys; not production signing or a field rate.", body)


FIGURES = {"06-artifact-trust.svg": ("artifact-trust.json", artifact_trust_figure)}
