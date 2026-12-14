"""Chapter 8 companion figures: aggregate views of field observations B5, B7 and B8.

Reads data/08-field-aggregates.json, which holds only cleared aggregate values (no
project, run or job identifiers and no per-job timings). Before drawing, verify()
checks the values against each other and against the public text: the evidence
companion's tables and sentences, and the published B7 total in
proofs/results/lifecycle-economics.json. A changed count or duration stops the build.

These are deliberately not copies of the original per-attempt charts, which stay
outside this repository. Every number drawn comes from the data file; only titles,
labels and explanatory wording are typed in.
"""
import json
import re
from pathlib import Path

from build_experiment_figures import svg, text

HERE = Path(__file__).resolve().parent
COMPANION = HERE.parent / "book" / "reference" / "08-evidence-companion.md"
ECONOMICS = HERE.parent.parent / "proofs" / "results" / "lifecycle-economics.json"
MUTED = "#475569"
MEASURABLE, INVALID, EMPTY = "#257de0", "#f4b740", "#cbd5e1"
UNION, EXCESS = "#1e3a5f", "#9cc3ee"


def n(value):
    return f"{value:,}"


def fail(message):
    raise SystemExit("08-field-aggregates.json: " + message)


def verify(data, companion=None, economics=None):
    companion = COMPANION.read_text() if companion is None else companion
    economics = json.loads(ECONOMICS.read_text()) if economics is None else economics
    b5, b7, b8 = data["b5"], data["b7"], data["b8"]

    # B5 interval identities, in exact seconds.
    a, u, e = b5["aggregate_seconds"], b5["union_seconds"], b5["envelope_seconds"]
    o, g = b5["overlap_excess_seconds"], b5["uncovered_seconds"]
    if a != u + o:
        fail("B5 aggregate is not union plus overlap excess")
    if e != u + g:
        fail("B5 envelope is not union plus uncovered interval")
    if o != a - e + g:
        fail("B5 overlap excess is not A - E + G")
    if not 1 < b5["peak_overlap"] <= b5["jobs"]:
        fail("B5 peak overlap outside 2..jobs")
    minutes = {"aggregate": a, "envelope": e, "overlap_excess": o}
    for key, seconds in minutes.items():
        if f"{seconds / 60:.2f}" != b5["published_minutes"][key]:
            fail(f"B5 {key} seconds do not round to the published minutes")
    for line in re.findall(r"^\|[^\n]*\|$", companion, re.M):
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) == 6 and cells[1] == str(b5["jobs"]) and cells[2] == b5["published_minutes"]["aggregate"]:
            row = cells
            break
    else:
        fail("B5 row not found in the evidence companion")
    if row[3] != b5["published_minutes"]["envelope"] or row[5] != str(b5["peak_overlap"]):
        fail("B5 envelope or peak differs from the evidence companion")
    if f"overlap excess is {b5['published_minutes']['overlap_excess']} minutes" not in companion:
        fail("B5 overlap excess differs from the evidence companion")

    # B7 dispositions and measurable subtotals.
    rows = b7["by_conclusion"]
    if sum(r["attempts"] for r in rows) != b7["attempts"]:
        fail("B7 attempts by conclusion do not sum to the total")
    for r in rows:
        if r["empty"] + r["invalid_timing"] + r["measurable"] != r["attempts"]:
            fail(f"B7 {r['conclusion']} dispositions do not sum to its attempts")
        if (r["measurable"] == 0) != (r["measurable_seconds"] == 0):
            fail(f"B7 {r['conclusion']} has seconds without measurable attempts, or the reverse")
        parts = b7["partial_sums"].get(r["conclusion"])
        if parts is not None and sum(parts) != r["measurable_seconds"]:
            fail(f"B7 {r['conclusion']} partial sums do not match its subtotal")
        table = re.search(r"^\| " + re.escape(r["conclusion"]) + r" \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", companion, re.M)
        if not table or [int(x) for x in table.groups()] != [r["attempts"], r["empty"], r["invalid_timing"], r["measurable"]]:
            fail(f"B7 {r['conclusion']} row differs from the evidence companion table")
    total = sum(r["measurable_seconds"] for r in rows)
    if total != b7["measurable_total_seconds"]:
        fail("B7 measurable subtotals do not sum to the total")
    published = {c["id"]: c for c in economics["published"]}["P24"]["published"]
    if published != total or f"{n(total)} job-seconds" not in companion:
        fail("B7 measurable total differs from the published total")
    if f"{b7['attempts']} advertised attempts" not in companion.replace("fifteen", "15") or \
            f"{b7['job_records']} job records" not in companion:
        fail("B7 attempt or job-record denominator differs from the evidence companion")

    # B8 retry histories.
    if b8["advertised_attempts"] != 2 * b8["histories"]:
        fail("B8 attempts are not two per history")
    if b8["earlier_empty"] + b8["later_nonempty"] != b8["advertised_attempts"]:
        fail("B8 earlier and later rosters do not cover every attempt")
    if b8["later_invalid_timing"] + b8["later_measurable"] != b8["later_nonempty"]:
        fail("B8 later dispositions do not sum to the nonempty later rosters")
    if not 0 <= b8["histories_overlapping_b7"] <= b8["histories"]:
        fail("B8 overlap with B7 is outside 0..histories")
    for phrase in (f"{b8['job_records']} job records", f"{n(b8['later_measurable_seconds'])} job-seconds"):
        if phrase not in companion:
            fail(f"B8 value '{phrase}' differs from the evidence companion")
    return data


def interval_figure(data):
    b5 = data["b5"]
    a, u, e = b5["aggregate_seconds"], b5["union_seconds"], b5["envelope_seconds"]
    o, g = b5["overlap_excess_seconds"], b5["uncovered_seconds"]
    x0, scale, top, row_h = 210, 300 / a, 78, 56

    def bar(y, parts):
        out, x = [], x0
        for seconds, colour in parts:
            w = seconds * scale
            out.append(f'<rect x="{x:.2f}" y="{y}" width="{max(w, 1.5):.2f}" height="24" fill="{colour}"/>')
            x += w
        return out, x

    body = [
        text(20, 30, f"One {b5['jobs']}-job workflow: three interval quantities, exact seconds", 18, "bold"),
        text(20, 52, "Dark: time covered by at least one job (union U). Light: overlap excess O. Each bar is labelled.",
             13, fill=MUTED),
    ]
    rows = [
        ("Aggregate A", "sum of every job's interval", [(u, UNION), (o, EXCESS)], f"{n(a)} s = {n(u)} U + {n(o)} O"),
        ("Union U", "covered by at least one job", [(u, UNION)], f"{n(u)} s"),
        ("Envelope E", "first start to last end", [(u, UNION), (g, "#e11d48")], f"{n(e)} s = {n(u)} U + {g} s uncovered"),
    ]
    for i, (name, meaning, parts, label) in enumerate(rows):
        y = top + i * row_h
        body.append(text(20, y + 12, name, 14, "bold"))
        body.append(text(20, y + 29, meaning, 12, fill=MUTED))
        rects, end = bar(y, parts)
        body += rects
        body.append(text(end + 10, y + 17, label, 13))
    y = top + 3 * row_h + 6
    notes = [
        f"Peak: {b5['peak_overlap']} job intervals overlapping at once. O = A − E + uncovered = {n(a)} − {n(e)} + {g} = {n(o)} s.",
        f"Published minutes {b5['published_minutes']['aggregate']}, {b5['published_minutes']['envelope']} and "
        f"{b5['published_minutes']['overlap_excess']} are these seconds rounded; do not subtract rounded minutes.",
        "Timestamp-derived. A, U and E measure different things; none is billed minutes, CPU time or a critical path,",
        "and the overlap does not show that any job is redundant. Aggregate view only; per-job timings are not published.",
    ]
    for k, line in enumerate(notes):
        body.append(text(20, y + k * 19, line, 12, fill=MUTED if k > 1 else "#172033"))
    desc = (f"Exact seconds for one {b5['jobs']}-job workflow: aggregate of job intervals A {n(a)}, union U {n(u)}, "
            f"envelope E {n(e)}, overlap excess O {n(o)}, uncovered interval {g}; A = U + O and E = U + uncovered. "
            f"Peak overlap {b5['peak_overlap']}. Rounded to the published {b5['published_minutes']['aggregate']}, "
            f"{b5['published_minutes']['envelope']} and {b5['published_minutes']['overlap_excess']} minutes. "
            "Timestamp-derived; not billed minutes, CPU time or a critical path.")
    return svg(780, y + 3 * 19 + 22, "Interval accounting for one observed 18-job workflow", desc, body)


def adverse_figure(data):
    b7 = data["b7"]
    rows = b7["by_conclusion"]
    x0, cell, top, row_h = 150, 40, 106, 40
    body = [
        text(20, 30, f"Adverse PR attempts: {b7['attempts']} attempts, {b7['job_records']} job records", 18, "bold"),
        text(20, 52, "Each box is one attempt. M: timing measurable. I: invalid timing withheld. E: empty roster.",
             13, fill=MUTED),
        text(20, 70, "Seconds are summed only over measurable attempts; nothing is imputed to I or E.", 13, fill=MUTED),
        text(20, top - 8, "Conclusion", 13, "bold"),
        text(x0, top - 8, "Attempts", 13, "bold"),
        text(x0 + 6 * cell + 20, top - 8, "Measurable job records", 13, "bold"),
        text(x0 + 6 * cell + 200, top - 8, "Recorded job-seconds", 13, "bold"),
    ]
    desc = []
    for i, r in enumerate(rows):
        y = top + i * row_h
        body.append(text(20, y + 21, r["conclusion"], 14))
        kinds = [("M", MEASURABLE, "white")] * r["measurable"] + [("I", INVALID, "#172033")] * r["invalid_timing"] + \
                [("E", EMPTY, "#172033")] * r["empty"]
        for j, (mark, colour, ink) in enumerate(kinds):
            x = x0 + j * cell
            body.append(f'<rect x="{x}" y="{y + 4}" width="{cell - 6}" height="{row_h - 10}" rx="3" fill="{colour}"/>')
            body.append(text(x + (cell - 6) / 2, y + 25, mark, 13, "bold", "middle", ink))
        seconds = n(r["measurable_seconds"]) if r["measurable"] else "none measurable"
        jobs = n(r["measurable_jobs"]) if r["measurable"] else "—"
        body.append(text(x0 + 6 * cell + 20, y + 21, jobs, 14))
        body.append(text(x0 + 6 * cell + 200, y + 21, seconds, 14))
        desc.append(f"{r['conclusion']}: {r['attempts']} attempts, {r['empty']} empty, {r['invalid_timing']} invalid timing, "
                    f"{r['measurable']} measurable with {r['measurable_jobs']} job records and {r['measurable_seconds']} s")
    y = top + len(rows) * row_h + 6
    m = sum(r["measurable"] for r in rows)
    empty = sum(r["empty"] for r in rows)
    invalid = sum(r["invalid_timing"] for r in rows)
    jobs = sum(r["measurable_jobs"] for r in rows)
    body.append(f'<line x1="20" y1="{y}" x2="760" y2="{y}" stroke="#94a3b8"/>')
    body.append(text(20, y + 22, "Total", 14, "bold"))
    body.append(text(x0, y + 22, f"{b7['attempts']}: {m} M, {invalid} I, {empty} E", 14, "bold"))
    body.append(text(x0 + 6 * cell + 20, y + 22, n(jobs), 14, "bold"))
    body.append(text(x0 + 6 * cell + 200, y + 22, n(b7["measurable_total_seconds"]), 14, "bold"))
    notes = [
        f"{n(b7['measurable_total_seconds'])} s is the total for the {m} measurable attempts only, not for all {b7['attempts']}.",
        "Recorded job intervals, not repair cost, avoided work or evidence that successful jobs could be reused.",
        "Purposive sample from three projects; no population or causal inference. Aggregate view only.",
    ]
    for k, line in enumerate(notes):
        body.append(text(20, y + 52 + k * 19, line, 12, fill=MUTED))
    desc.append(f"Total {b7['attempts']} attempts and {b7['job_records']} job records; {m} measurable attempts with {jobs} "
                f"job records record {b7['measurable_total_seconds']} job-seconds; no cost is imputed to the {empty} empty "
                f"and {invalid} invalid-timing attempts")
    return svg(780, y + 52 + 3 * 19 + 8, "Adverse PR attempts by conclusion and timing disposition", "; ".join(desc) + ".", body)


def retry_figure(data):
    b8 = data["b8"]
    h = b8["histories"]
    x0, cell, top = 230, 80, 104
    body = [
        text(20, 30, f"Retry histories: {h} histories, {b8['advertised_attempts']} advertised attempts, "
                     f"{b8['job_records']} job records", 18, "bold"),
        text(20, 52, "Each box is one attempt, grouped by position; order within a row is not meaningful.", 13, fill=MUTED),
        text(20, 70, "E: empty roster. M: timing measurable. I: invalid timing withheld.", 13, fill=MUTED),
    ]
    rows = [
        ("Earlier attempts", [("E", EMPTY, "#172033")] * b8["earlier_empty"], f"{b8['earlier_empty']} of {h} rosters empty"),
        ("Later attempts", [("M", MEASURABLE, "white")] * b8["later_measurable"] + [("I", INVALID, "#172033")] * b8["later_invalid_timing"],
         f"{b8['later_measurable']} measurable: {n(b8['later_measurable_seconds'])} job-seconds"),
    ]
    for i, (name, kinds, label) in enumerate(rows):
        y = top + i * 54
        body.append(text(20, y + 24, name, 14, "bold"))
        for j, (mark, colour, ink) in enumerate(kinds):
            x = x0 + j * (cell * 0.6)
            body.append(f'<rect x="{x:.1f}" y="{y + 4}" width="{cell * 0.6 - 6:.1f}" height="32" rx="3" fill="{colour}"/>')
            body.append(text(x + (cell * 0.6 - 6) / 2, y + 26, mark, 13, "bold", "middle", ink))
        body.append(text(x0 + h * cell * 0.6 + 20, y + 25, label, 14))
    y = top + 2 * 54 + 16
    lines = [
        (f"Histories with nonempty earlier and later rosters repeating an exact job: {b8['qualifying_repeated_work_histories']} of {h}.", "#172033"),
        (f"{b8['histories_overlapping_b7']} histories are the same observations as the adverse-attempt sample; do not add the two samples.", "#172033"),
        ("An empty earlier roster does not show zero earlier cost, and the attempt counter alone does not show repeated", MUTED),
        ("executed verification. Purposive, targeted sample; says nothing about how often repetition occurs elsewhere.", MUTED),
    ]
    for k, (line, ink) in enumerate(lines):
        body.append(text(20, y + k * 20, line, 12 if ink == MUTED else 13, fill=ink))
    desc = (f"{h} retry histories with {b8['advertised_attempts']} advertised attempts and {b8['job_records']} job records. "
            f"All {b8['earlier_empty']} earlier attempts have empty rosters. Of the {b8['later_nonempty']} later attempts, "
            f"{b8['later_measurable']} are measurable and record {b8['later_measurable_seconds']} job-seconds and "
            f"{b8['later_invalid_timing']} has invalid timing withheld. {b8['qualifying_repeated_work_histories']} histories meet "
            f"the repeated executed work criterion; {b8['histories_overlapping_b7']} overlap the adverse-attempt sample. "
            "Empty earlier rosters do not establish zero earlier cost.")
    return svg(780, y + 4 * 20 + 6, "Retry histories: attempt rosters and timing dispositions", desc, body)


def _checked(builder):
    return lambda data: builder(verify(data))


FIGURES = {
    "08-b5-interval-accounting.svg": ("data/08-field-aggregates.json", _checked(interval_figure)),
    "08-b7-adverse-attempts.svg": ("data/08-field-aggregates.json", _checked(adverse_figure)),
    "08-b8-retry-histories.svg": ("data/08-field-aggregates.json", _checked(retry_figure)),
}
