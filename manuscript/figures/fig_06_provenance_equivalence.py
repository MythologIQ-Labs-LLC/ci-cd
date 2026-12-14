"""Chapter 6 figure: identity, provenance and target semantics recorded per case.

Reads proofs/results/provenance-equivalence.json (the dispositions retained from
one Linux x86_64 machine) and draws one row per recorded case and target, with a
cell for each of the three checks and the resulting disposition. Every case name,
target, check outcome, disposition and note comes from that file.
"""
import re

from build_experiment_figures import svg, text

PASS, FAIL, NONE = "#d1fae5", "#fecaca", "#e2e8f0"
CHECKS = ("identity", "provenance", "semantics")


def _order(rows):
    targets = []
    for r in rows:
        if r["target"] not in targets:
            targets.append(r["target"])

    def key(r):
        m = re.match(r"C(\d+)", r["case"])
        return (int(m.group(1)) if m else 10 ** 6, targets.index(r["target"]))

    return sorted(rows, key=key)


def _label(row):
    m = re.match(r"(C\d+)-(.*)", row["case"])
    name = f"{m.group(1)} {m.group(2).replace('-', ' ')}" if m else "All cases"
    return f"{name} @ {row['target']}"


def _disposition(row):
    d = row["disposition"]
    if d == "reject":
        return f"reject at {row['rejected_at']}", FAIL
    if d in ("promote", "reproduced"):
        return d, PASS
    if d == "NOT_RUN":
        return "NOT_RUN", NONE
    return d, FAIL


def _note(row):
    if row["disposition"] == "NOT_RUN":
        return row.get("reason", "")
    if "identity" not in row:
        if row.get("differs_from_clang"):
            return "same digest as the first gcc build; differs from clang"
        return ""
    if row["rejected_at"] == "provenance":
        return row["provenance_note"] + "; semantics: " + row["semantics_note"]
    if row["rejected_at"] == "identity":
        return "semantics: " + row["semantics_note"]
    if not row["semantics"]:
        return row["semantics_note"]
    return ""


def provenance_figure(data):
    rows = _order(data["rows"])
    x_label, x_check, check_w, x_disp, disp_w, x_note = 20, 330, 96, 0, 170, 0
    x_disp = x_check + len(CHECKS) * check_w + 8
    x_note = x_disp + disp_w + 12
    top, row_h = 96, 28
    body = [
        text(20, 30, "Constructed promotion gate: three checks recorded separately for each case", 18, "bold"),
        text(20, 52, f"{data['executed']} executed, {data['not_run']} NOT_RUN on one Linux x86_64 machine. "
                     f"Oracle: {data['oracle']}. Green: check passed. Red: failed. Grey: not executed.", 13,
             fill="#475569"),
    ]
    for j, name in enumerate(CHECKS):
        body.append(text(x_check + j * check_w + check_w / 2, top - 10, name.capitalize(), 13, "bold", "middle"))
    body.append(text(x_disp + disp_w / 2, top - 10, "Disposition", 13, "bold", "middle"))
    body.append(text(x_note, top - 10, "Recorded reason", 13, "bold"))
    desc = []
    for i, r in enumerate(rows):
        y = top + i * row_h
        body.append(text(x_label, y + 19, _label(r), 12))
        cells = []
        for j, name in enumerate(CHECKS):
            x = x_check + j * check_w
            if name in r:
                value, colour = ("pass", PASS) if r[name] else ("fail", FAIL)
            else:
                value, colour = ("not gated" if r["disposition"] != "NOT_RUN" else "not run"), NONE
            body.append(f'<rect x="{x + 2}" y="{y + 2}" width="{check_w - 4}" height="{row_h - 4}" fill="{colour}"/>')
            body.append(text(x + check_w / 2, y + 19, value, 11, anchor="middle"))
            cells.append(f"{name} {value}")
        disp, colour = _disposition(r)
        body.append(f'<rect x="{x_disp + 2}" y="{y + 2}" width="{disp_w - 4}" height="{row_h - 4}" fill="{colour}"/>')
        body.append(text(x_disp + disp_w / 2, y + 19, disp, 11, "bold", "middle"))
        note = _note(r)
        if note:
            body.append(text(x_note, y + 19, note, 11, fill="#475569"))
        desc.append(f"{_label(r)}: " + ", ".join(cells) + f"; {disp}" + (f" ({note})" if note else ""))
    foot = top + len(rows) * row_h + 22
    body.append(text(20, foot, "Constructed fixture by one author; dispositions registered before the run. "
                               "Local toolchains only; no claim for any NOT_RUN platform.", 12, fill="#475569"))
    width = x_note + 580
    return svg(width, foot + 18,
               "Constructed artifact gate: identity, provenance and target-semantics outcomes per case",
               " | ".join(desc) + ". Constructed fixture on one Linux x86_64 machine; not a production rate.",
               body)


FIGURES = {"06-provenance-equivalence.svg": ("provenance-equivalence.json", provenance_figure)}
