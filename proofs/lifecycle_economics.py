#!/usr/bin/env python3
"""R11: lifecycle economics with consistent denominators and exact arithmetic.

Part 1 recomputes the self-contained arithmetic published in Chapter 8 and its
solutions. Part 2 recomputes interval quantities from this program's own hosted
run (issue 8 receipt), retained as a field-limited extract. Part 3 is a
synthetic cost model for full, selective and reuse strategies, computed with
exact fractions and checked against an independent count over enumerated
changes. No result is an invoice, a measured price or a real saving.

`--extract RAW_DIR` rebuilds the Part 2 extract from the raw Actions API
listings (runs.json and jobs.*.json); it is not needed for the default run.
"""
import glob
import hashlib
import json
import math
import os
import sys
from datetime import datetime, timezone
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "results", "hosted-run-2026-12-12.json")
SWEEP = os.path.join(HERE, "results", "lifecycle-economics-sweep.csv")
DEFECTS = ("double_count_maintenance", "per_attempt_denominator", "drop_holds", "rank_ineligible",
           "unobserved_as_zero", "envelope_for_aggregate", "round_before_sum")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def pct(x):
    return f"{float(x) * 100:.2f}%"


# ---------------------------------------------------------------- intervals
def intervals(pairs):
    require(pairs, "empty roster is not a verified zero")
    for s, e in pairs:
        require(isinstance(s, int) and isinstance(e, int) and e >= s, f"invalid interval {(s, e)}")
    aggregate = sum(e - s for s, e in pairs)
    union, cur_s, cur_e = 0, None, None
    for s, e in sorted(pairs):
        if cur_e is None or s > cur_e:
            if cur_e is not None:
                union += cur_e - cur_s
            cur_s, cur_e = s, e
        else:
            cur_e = max(cur_e, e)
    union += cur_e - cur_s
    envelope = max(e for _, e in pairs) - min(s for s, _ in pairs)
    return dict(aggregate=aggregate, union=union, envelope=envelope)


# ---------------------------------------------------------------- part 1
def published_claims():
    """Each claim: published value(s) copied from the text, and an independent recomputation."""
    ch, sol = "chapters/08-lifecycle-portfolio-economics.md", "practice/08-economics-solutions.md"
    comp = "reference/08-evidence-companion.md"
    claims = []

    def add(cid, source, statement, published, computed):
        claims.append(dict(id=cid, source=source, statement=statement, published=published, computed=computed,
                           disposition="reproduces" if published == computed else "does not reproduce"))

    add("P01", ch, "Case B envelope = union 14,785 + 6", 14791, 14785 + 6)
    add("P02", ch, "Case B aggregate 107,399 >= union 14,785", True, 107399 >= 14785)
    add("P03", ch, "table consistency: each roster's aggregate >= envelope; Case G 377 <= 13 jobs x 74 s",
        [True] * 5, [377 >= 74, 107399 >= 14791, 326 >= 128, 1709 >= 810, 377 <= 13 * 74])
    add("P04", ch + " / " + sol, "two 61 s jobs meter 4 minutes; one 122 s job meters 3", [4, 3],
        [2 * math.ceil(61 / 60), math.ceil(122 / 60)])
    add("P05", "proofs/intervals.py", "(0,5),(2,6),(8,10): A, U, E", [11, 8, 10],
        list(intervals([(0, 5), (2, 6), (8, 10)]).values()))
    add("P06", ch, "naive 190 vs union 160 overstates by 18.75%", "18.75%", pct(F(190 - 160, 160)))
    add("P07", ch + " / " + sol, "600 + 400 = 1,000; known subtotal after a 200 credit = 800; forged 1,800",
        [1000, 800, 1800], [600 + 400, 1000 - 200, 800 + 1000])
    add("P08", ch, "known 100 with credit in [-50, 0] lies in [50, 100]", [50, 100], [100 - 50, 100 + 0])
    add("P09", ch, "88 contrasts = 46 + 22 + 20", 88, 46 + 22 + 20)
    add("P10", ch, "each policy row sums to 100 workloads", [100] * 4,
        [sum(r) for r in ((86, 0, 14), (77, 7, 16), (53, 30, 17), (19, 80, 1))])
    add("P11", ch, "5 policies x 100 = 500 trajectories; x 24 = 12,000 records", [500, 12000], [5 * 100, 5 * 100 * 24])
    add("P12", ch + " / " + sol, "90 - 68 = 22 calls, 24.44%", [22, "24.44%"], [90 - 68, pct(F(90 - 68, 90))])
    add("P13", ch, "84 holds = 78 + 6", 84, 78 + 6)
    add("P14", ch, "two 0.6 detectors: union in [0.6, 1], 0.84 if independent", ["0.6", "1", "0.84"],
        [str(float(max(F(6, 10), F(6, 10)))), str(float(min(F(1), F(6, 10) + F(6, 10)))).rstrip("0").rstrip("."),
         str(float(1 - (1 - F(6, 10)) ** 2))])
    add("P15", ch + " / " + sol, "expected gain 2 at p=0.02, -7 at p=0.005", [2, -7],
        [F(2, 100) * F(6, 10) * 1000 - 10, F(5, 1000) * F(6, 10) * 1000 - 10])
    add("P16", ch + " / " + sol, "expected loss 10, CVaR95 200; fixed alternative 15 / 15", [10, 200, 15, 15],
        [F(1, 100) * 1000, 1000 * min(F(1, 100), F(5, 100)) / F(5, 100), 15, 15])
    add("P17", ch, "288 x 4 = 1,152; memberships 187 + 6 + 23 + 73 = 288 cells + 1 tie", [1152, 289],
        [288 * 4, 187 + 6 + 23 + 73])
    add("P18", ch + " / " + sol, "Case I 122 + 113 = 235 s", 235, 122 + 113)
    add("P19", sol, "Exercise 3: consumer at 9 or 5; both orders end at 9", [9, 5, 9], [4 + 3 + 2, 3 + 2, 3 + 2 + 4])
    add("P20", sol, "Exercise 5: required-first leaves 1 unit", 1, 4 - 3)
    add("P21", sol, "Exercise 9: net -40 at year 2, +20 at year 4", [-40, 20], [-80 - 20 + 2 * 30, -80 - 20 + 4 * 30])
    add("P22", comp, "both families avoid 70 of 140 candidate detector executions (half)", [70, "50.00%"],
        [140 - 70, pct(F(70, 140))])

    # B5: sum 32.60, envelope 3.07, stated overlap excess (A - U) 29.57, all minutes to 2 decimals.
    # The companion states the uncovered interval inside the envelope (E - U) as two seconds.
    a_lo, a_hi = F(32595, 1000), F(32605, 1000)
    e_lo, e_hi = F(3065, 1000), F(3075, 1000)
    x_lo, x_hi = F(29565, 1000), F(29575, 1000)
    ae = (a_lo - e_hi, a_hi - e_lo)  # open range of A - E
    gap_lo = max(F(0), (x_lo - ae[1]) * 60)
    gap_hi = (x_hi - ae[0]) * 60
    stated_gap = 2
    claims.append(dict(
        id="P23", source=ch + " / " + comp,
        statement="B5: sum 32.60 min, envelope 3.07 min, overlap excess 29.57 min, uncovered 2 s",
        published=29.57, computed=dict(a_minus_e_range=[float(ae[0]), float(ae[1])],
                                       uncovered_seconds_consistent_range=[float(gap_lo), float(gap_hi)],
                                       stated_uncovered_seconds=stated_gap,
                                       consistent=gap_lo <= stated_gap <= gap_hi),
        disposition="consistent within rounding; inputs not checkable",
        note="A - E alone lies between 29.52 and 29.54, so the chapter's figures alone do not give 29.57. With the "
             "companion's two-second uncovered interval, A - U falls inside the rounding range of 29.57. The raw "
             "records are not public, so the 2 s itself is not checked. Pre-registration expected indeterminate."))
    part = 2408 + 2442 + 3460 + 10207
    claims.append(dict(
        id="P24", source=comp, statement="B7: four partial sums within the 23,703 s measurable total",
        published=23703, computed=dict(partial_sum=part, remaining=23703 - part, within=part <= 23703),
        disposition="indeterminate without raw data",
        note="The six attempts named account for 18,517 s; the remaining 5,186 s belongs to the other measurable attempts and cannot be checked here."))
    return claims


# ---------------------------------------------------------------- part 2
def ts(s):
    return int(datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp())


def extract(raw_dir):
    names = ["runs.json"] + sorted(os.path.basename(p) for p in glob.glob(os.path.join(raw_dir, "jobs.*.json")))
    digests = {n: hashlib.sha256(open(os.path.join(raw_dir, n), "rb").read()).hexdigest() for n in names}
    combined = hashlib.sha256("".join(f"{digests[n]}  {n}\n" for n in names).encode()).hexdigest()
    runs = {r["id"]: r for r in json.load(open(os.path.join(raw_dir, "runs.json")))["workflow_runs"]}
    jobs = []
    for n in names[1:]:
        for j in json.load(open(os.path.join(raw_dir, n)))["jobs"]:
            jobs.append(dict(run_id=j["run_id"], workflow=runs[j["run_id"]]["name"], job=j["name"],
                             label=j["labels"][0] if j["labels"] else None, conclusion=j["conclusion"],
                             started_at=j["started_at"], completed_at=j["completed_at"]))
    return dict(source="Actions API run and job listings for this repository's draft PR 29 harness (issue 8), "
                       "2026-12-12; field-limited extract", raw_files=digests,
                combined="sha256sum runs.json jobs.*.json | sha256sum = " + combined,
                runs=len(runs), jobs=sorted(jobs, key=lambda x: (x["run_id"], x["job"])))


def hosted(defect=None):
    data = json.load(open(EXTRACT))
    ran = [j for j in data["jobs"] if j["conclusion"] in ("success", "failure")]
    anomalies = [dict(workflow=j["workflow"], job=j["job"], conclusion=j["conclusion"],
                      seconds=ts(j["completed_at"]) - ts(j["started_at"]))
                 for j in data["jobs"] if j not in ran or ts(j["completed_at"]) < ts(j["started_at"])]
    by_label = {}
    for j in ran:
        by_label.setdefault(j["label"], []).append((ts(j["started_at"]), ts(j["completed_at"])))
    labels = {}
    for label, pairs in sorted(by_label.items()):
        q = intervals(pairs)
        if defect == "envelope_for_aggregate":
            q["aggregate"] = q["envelope"]
        q["metered_minutes_illustrative"] = sum(math.ceil((e - s) / 60) for s, e in pairs)
        q["jobs"] = len(pairs)
        labels[label] = q
    every = [(ts(j["started_at"]), ts(j["completed_at"])) for j in ran]
    return dict(combined=data["combined"], runs=data["runs"], jobs=len(data["jobs"]),
                conclusions={c: sum(j["conclusion"] == c for j in data["jobs"])
                             for c in ("success", "failure", "skipped")},
                by_label=labels, all_ran=intervals(every), excluded=anomalies,
                receipt_spend_seconds={"ubuntu-latest": 223, "windows-latest": 14, "macos-latest": 8},
                billing="not observed: public-repository standard runners per the program owner; no invoice "
                        "inspected; metered minutes use the chapter's illustrative per-job rounding")


# ---------------------------------------------------------------- part 3
N_OBLIGATIONS, N_CHANGES = 10, 20


def reuse_cost(c, v, s, m, h, defect=None):
    per = h * v + (1 - h) * (c + s)
    if defect == "round_before_sum":
        per = F(round(per))
    total = N_OBLIGATIONS * per + m
    if defect == "double_count_maintenance":
        total += m
    return total


def reuse_enumerated(c, v, s, m, h):
    hits = int(h * N_OBLIGATIONS * N_CHANGES)
    require(hits == h * N_OBLIGATIONS * N_CHANGES, "hit rate must give whole hits")
    cost = 0
    for i in range(N_OBLIGATIONS * N_CHANGES):
        cost += v if i < hits else c + s
    return F(cost + m * N_CHANGES, N_CHANGES)


def selective(c, a, u, ms, stale=0):
    """Enumerated: u of changes fall back to full, the rest run the affected fraction a.
    `stale` changes run one obligation fewer than their closure requires."""
    full = N_OBLIGATIONS * c
    fallback = int(u * N_CHANGES)
    require(fallback == u * N_CHANGES and a * N_OBLIGATIONS == int(a * N_OBLIGATIONS), "whole counts only")
    cost, coverage_ok = 0, True
    for i in range(N_CHANGES):
        if i < fallback:
            cost += full
        else:
            required = int(a * N_OBLIGATIONS)
            ran = required - (1 if i - fallback < stale else 0)
            coverage_ok &= ran == required
            cost += ran * c
        cost += ms
    return F(cost, N_CHANGES), coverage_ok


def denominators(defect=None):
    qualified, failed_then_rerun, held = 18, 4, 2
    full, held_spent = 60, 30
    total = qualified * full + failed_then_rerun * full + held * held_spent
    if defect == "per_attempt_denominator":
        return total, F(total - held * held_spent, qualified + failed_then_rerun)
    if defect == "drop_holds":
        return total, F(total - held * held_spent, qualified)
    return total, F(total, qualified)


def model(defect=None):
    rows = {}
    full6, full1 = N_OBLIGATIONS * 6, N_OBLIGATIONS * 1
    m1 = reuse_cost(6, 1, 1, 2, F(8, 10), defect)
    rows["M1"] = dict(full=full6, reuse=m1, enumerated=reuse_enumerated(6, 1, 1, 2, F(8, 10)))
    m2 = reuse_cost(1, 1, 1, 2, F(8, 10), defect)
    rows["M2"] = dict(full=full1, reuse=m2, enumerated=reuse_enumerated(1, 1, 1, 2, F(8, 10)))
    # Break-even: 10*(h*v + (1-h)*(c+s)) + m = 10*c  =>  h* = (10*s + m) / (10*(c + s - v))
    h_star = F(10 * 1 + 2, 10 * (6 + 1 - 1))
    rows["M3"] = dict(break_even_h=h_star, reuse_at_break_even=reuse_enumerated(6, 1, 1, 2, h_star), full=full6)
    sel, ok = selective(6, F(3, 10), F(1, 4), 5)
    rows["M4"] = dict(full=full6, selective=sel, eligible=ok)
    stale, ok5 = selective(6, F(3, 10), F(1, 4), 5, stale=2)
    rows["M5"] = dict(full=full6, selective=stale if (ok5 or defect == "rank_ineligible") else None,
                      eligible=ok5 or defect == "rank_ineligible")
    total, per = denominators(defect)
    rows["M6"] = dict(total=total, per_qualified=per)
    # M7 (added after registration): maintenance not observed; cannot be priced.
    rows["M7"] = dict(full=full6, reuse=reuse_cost(6, 1, 1, 0, F(8, 10)) if defect == "unobserved_as_zero" else None,
                      note="maintenance unobserved; reuse cost indeterminate")
    return rows


def model_dispositions(rows):
    d = {}
    d["M1"] = f"reuse {rows['M1']['reuse']} vs full {rows['M1']['full']}"
    d["M2"] = f"reuse {rows['M2']['reuse']} vs full {rows['M2']['full']}"
    d["M3"] = f"break-even h = {rows['M3']['break_even_h']}"
    d["M4"] = f"selective {rows['M4']['selective']} vs full {rows['M4']['full']}"
    d["M5"] = "ineligible" if not rows["M5"]["eligible"] else f"selective {rows['M5']['selective']}"
    d["M6"] = f"total {rows['M6']['total']}, per qualified {rows['M6']['per_qualified']}"
    d["M7"] = "indeterminate" if rows["M7"]["reuse"] is None else f"reuse {rows['M7']['reuse']}"
    return d


REGISTERED = {
    "M1": "reuse 24 vs full 60",
    "M2": "reuse 14 vs full 10",
    "M3": "break-even h = 1/5",
    "M4": "selective 67/2 vs full 60",
    "M5": "ineligible",
    "M6": "total 1380, per qualified 230/3",
    "M7": "indeterminate",
}


def sweep():
    lines = ["h,c,full_per_change,reuse_per_change,reuse_minus_full"]
    for c in (1, 2, 6):
        for step in range(21):
            h = F(step, 20)
            r = reuse_cost(c, 1, 1, 2, h)
            lines.append(f"{float(h):.2f},{c},{N_OBLIGATIONS * c},{float(r):.2f},{float(r - N_OBLIGATIONS * c):.2f}")
    return "\n".join(lines) + "\n"


def report(defect=None):
    claims = published_claims()
    host = hosted(defect)
    rows = model(defect)
    disp = model_dispositions(rows)
    found = [f"{k}: {disp[k]}, registered {REGISTERED[k]}" for k in REGISTERED if disp[k] != REGISTERED[k]]
    for k in ("M1", "M2"):
        if rows[k]["reuse"] != rows[k]["enumerated"]:
            found.append(f"{k}: closed form {rows[k]['reuse']} differs from enumeration {rows[k]['enumerated']}")
    if rows["M3"]["reuse_at_break_even"] != rows["M3"]["full"]:
        found.append("M3: enumeration at h* does not equal full")
    spend = {k: v["aggregate"] for k, v in host["by_label"].items()}
    if spend != host["receipt_spend_seconds"]:
        found.append(f"hosted spend {spend} differs from the issue 8 receipt {host['receipt_spend_seconds']}")
    found += [f"{c['id']}: {c['computed']} vs published {c['published']}" for c in claims
              if c["disposition"] == "does not reproduce"]
    to_text = lambda o: json.loads(json.dumps(o, default=lambda v: int(v) if v.denominator == 1 else str(v)))
    return dict(experiment="R11 lifecycle economics and evidence reuse (local, exact arithmetic)",
                scope="Part 1 published arithmetic; Part 2 this program's own hosted demonstration run; Part 3 "
                      "synthetic stipulated units. Nothing here is an invoice, a measured price or a saving.",
                defect=defect, published=to_text(claims), hosted=host, model=to_text(rows), dispositions=disp,
                deviations=found)


def main(argv):
    if argv[:1] == ["--extract"]:
        require(len(argv) == 2, "usage: lifecycle_economics.py --extract RAW_DIR")
        print(json.dumps(extract(argv[1]), indent=1, sort_keys=True))
        return 0
    if argv[:1] == ["--sweep"]:
        require(len(argv) == 1, "usage: lifecycle_economics.py --sweep")
        sys.stdout.write(sweep())
        return 0
    require(len(argv) <= 1 and (not argv or argv[0] in DEFECTS), f"usage: lifecycle_economics.py [--sweep | {'|'.join(DEFECTS)}]")
    out = report(argv[0] if argv else None)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 1 if out["deviations"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
