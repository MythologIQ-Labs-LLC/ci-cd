"""Regression tests for R11 (lifecycle economics and evidence reuse).

Expected values below are worked by hand from the pre-registration on issue 16;
they are not imported from the module.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F

import lifecycle_economics as le

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "lifecycle_economics.py")

# M1: 10 x (0.8 x 1 + 0.2 x (6 + 1)) + 2 = 24.  M2: 10 x (0.8 + 0.2 x 2) + 2 = 14.
# M3: 10 x (h + 7(1 - h)) + 2 = 60  =>  72 - 60h = 60  =>  h = 1/5.
# M4: (5 x 60 + 15 x 18 + 20 x 5) / 20 = 670 / 20 = 33.5.
# M6: 18 x 60 + 4 x 60 + 2 x 30 = 1,380; per qualified 1,380 / 18 = 230/3.
ORACLE = {
    "M1": "reuse 24 vs full 60",
    "M2": "reuse 14 vs full 10",
    "M3": "break-even h = 1/5",
    "M4": "selective 67/2 vs full 60",
    "M5": "ineligible",
    "M6": "total 1380, per qualified 230/3",
    "M7": "indeterminate",
}
FLIPS = {
    "double_count_maintenance": {"M1", "M2"},
    "per_attempt_denominator": {"M6"},
    "drop_holds": {"M6"},
    "rank_ineligible": {"M5"},
    "unobserved_as_zero": {"M7"},
    "envelope_for_aggregate": {"hosted"},
    "round_before_sum": {"M1", "M2"},
}


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, check=False)
    return p.returncode, p.stdout, p.stderr


class Model(unittest.TestCase):
    def test_registration_equals_the_hand_oracle(self):
        self.assertEqual(le.REGISTERED, ORACLE)

    def test_dispositions_match_the_hand_oracle(self):
        self.assertEqual(le.model_dispositions(le.model()), ORACLE)

    def test_exact_values(self):
        rows = le.model()
        self.assertEqual(rows["M1"]["reuse"], F(24))
        self.assertEqual(rows["M2"]["reuse"], F(14))
        self.assertEqual(rows["M3"]["break_even_h"], F(1, 5))
        self.assertEqual(rows["M4"]["selective"], F(67, 2))
        self.assertEqual(rows["M6"]["per_qualified"], F(230, 3))
        self.assertIsNone(rows["M5"]["selective"])
        self.assertIsNone(rows["M7"]["reuse"])

    def test_enumeration_agrees_with_closed_form(self):
        for c, h in ((6, F(8, 10)), (1, F(8, 10)), (6, F(1, 5)), (2, F(1, 2)), (6, F(0)), (6, F(1))):
            self.assertEqual(le.reuse_cost(c, 1, 1, 2, h), le.reuse_enumerated(c, 1, 1, 2, h), (c, h))

    def test_break_even_equals_full_and_brackets_change_sign(self):
        self.assertEqual(le.reuse_enumerated(6, 1, 1, 2, F(1, 5)), 60)
        self.assertGreater(le.reuse_cost(6, 1, 1, 2, F(15, 100)), 60)
        self.assertLess(le.reuse_cost(6, 1, 1, 2, F(25, 100)), 60)

    def test_stale_closure_is_ineligible_even_though_cheaper(self):
        cost, ok = le.selective(6, F(3, 10), F(1, 4), 5, stale=2)
        self.assertFalse(ok)
        self.assertLess(cost, F(67, 2))
        self.assertEqual(le.selective(6, F(3, 10), F(1, 4), 5), (F(67, 2), True))

    def test_whole_counts_are_required(self):
        with self.assertRaises(RuntimeError):
            le.reuse_enumerated(6, 1, 1, 2, F(1, 3))
        for a, u in ((F(3, 10), F(1, 3)), (F(1, 3), F(1, 4))):
            with self.assertRaises(RuntimeError):
                le.selective(6, a, u, 5)

    def test_defect_values_worked_by_hand(self):
        # M5 under rank_ineligible: 5 x 60 + 13 x 18 + 2 x 12 + 20 x 5 = 658; 658 / 20 = 329/10.
        self.assertEqual(le.report("rank_ineligible")["dispositions"]["M5"], "selective 329/10")
        # M7 under unobserved_as_zero: 10 x 2.2 + 0 = 22.
        self.assertEqual(le.report("unobserved_as_zero")["dispositions"]["M7"], "reuse 22")
        # M6 per attempt: (1,380 - 60) / 22 = 60; holds dropped: 1,320 / 18 = 220/3.
        self.assertEqual(le.denominators("per_attempt_denominator"), (1380, F(60)))
        self.assertEqual(le.denominators("drop_holds"), (1380, F(220, 3)))


class Intervals(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(le.intervals([(0, 5), (2, 6), (8, 10)]), dict(aggregate=11, union=8, envelope=10))

    def test_touching_and_nested(self):
        self.assertEqual(le.intervals([(0, 4), (4, 6), (1, 2)]), dict(aggregate=7, union=6, envelope=6))

    def test_zero_length_is_valid(self):
        self.assertEqual(le.intervals([(3, 3)]), dict(aggregate=0, union=0, envelope=0))
        self.assertEqual(le.intervals([(0, 2), (2, 2)]), dict(aggregate=2, union=2, envelope=2))

    def test_refuses_empty_and_inverted(self):
        for bad in ([], [(5, 4)]):
            with self.assertRaises(RuntimeError):
                le.intervals(bad)


class Published(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.claims = {c["id"]: c for c in le.published_claims()}

    def test_counts(self):
        disp = [c["disposition"] for c in self.claims.values()]
        self.assertEqual(len(disp), 24)
        self.assertEqual(disp.count("reproduces"), 22)
        self.assertNotIn("does not reproduce", disp)

    def test_b5_and_b7(self):
        b5, b7 = self.claims["P23"], self.claims["P24"]
        self.assertTrue(b5["computed"]["consistent"])
        self.assertEqual([float(x) for x in b5["computed"]["uncovered_seconds_consistent_range"]], [1.5, 3.3])
        self.assertEqual(b7["computed"]["partial_sum"], 18517)
        self.assertEqual(b7["computed"]["remaining"], 5186)
        self.assertEqual(b7["disposition"], "indeterminate without raw data")

    def test_selected_values(self):
        self.assertEqual(self.claims["P04"]["computed"], [4, 3])
        self.assertEqual(self.claims["P06"]["computed"], "18.75%")
        self.assertEqual(self.claims["P12"]["computed"], [22, "24.44%"])
        self.assertEqual(self.claims["P17"]["computed"], [1152, 289])


class Hosted(unittest.TestCase):
    def test_reproduces_the_issue_8_receipt(self):
        h = le.hosted()
        self.assertEqual({k: v["aggregate"] for k, v in h["by_label"].items()},
                         {"ubuntu-latest": 223, "windows-latest": 14, "macos-latest": 8})
        self.assertEqual((h["runs"], h["jobs"]), (27, 55))
        self.assertEqual(h["conclusions"], {"success": 48, "failure": 5, "skipped": 2})
        self.assertTrue(h["combined"].endswith("88b261263285d21429aeff02adaeb810a8236d11101d9c0d71e55369b9afdd2d"))

    def test_inverted_interval_is_kept_and_excluded(self):
        excluded = {(x["job"], x["seconds"]) for x in le.hosted()["excluded"]}
        self.assertEqual(excluded, {("promote", -1), ("docs", 0)})

    def test_union_never_exceeds_aggregate_or_envelope(self):
        for q in le.hosted()["by_label"].values():
            self.assertLessEqual(q["union"], q["aggregate"])
            self.assertLessEqual(q["union"], q["envelope"])

    def test_extract_holds_only_named_fields(self):
        data = json.load(open(le.EXTRACT))
        keys = {k for j in data["jobs"] for k in j}
        self.assertEqual(keys, {"run_id", "workflow", "job", "label", "conclusion", "started_at", "completed_at"})


class Sweep(unittest.TestCase):
    def test_committed_sweep_matches(self):
        self.assertEqual(open(le.SWEEP).read(), le.sweep())

    def test_endpoints(self):
        rows = [r.split(",") for r in le.sweep().splitlines()[1:]]
        self.assertEqual(len(rows), 63)
        self.assertIn(["1.00", "6", "60", "12.00", "-48.00"], rows)
        self.assertIn(["0.00", "1", "10", "22.00", "12.00"], rows)
        self.assertIn(["0.20", "6", "60", "60.00", "0.00"], rows)


class PlantedDefects(unittest.TestCase):
    def test_each_defect_is_caught_where_registered(self):
        for defect, where in FLIPS.items():
            out = le.report(defect)
            hit = {d.split(":")[0] for d in out["deviations"]}
            hit = {"hosted" if h.startswith("hosted") else h for h in hit}
            self.assertEqual(hit, where, defect)

    def test_correct_run_has_no_deviations(self):
        self.assertEqual(le.report()["deviations"], [])


class Cli(unittest.TestCase):
    def test_default_exits_zero(self):
        code, out, _ = run()
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["dispositions"], ORACLE)

    def test_defect_exits_one(self):
        code, out, _ = run("drop_holds")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out)["defect"], "drop_holds")

    def test_refuses_unknown_and_extra_arguments(self):
        for args in (("bogus",), ("drop_holds", "x"), ("--extract",), ("--extract", "a", "b"), ("--sweep", "x")):
            code, out, err = run(*args)
            self.assertNotEqual(code, 0, args)
            self.assertEqual(out, "", args)
            self.assertIn("usage", err, args)

    def test_sweep_flag_prints_the_committed_csv(self):
        code, out, _ = run("--sweep")
        self.assertEqual((code, out), (0, open(le.SWEEP).read()))

    def test_extract_keeps_named_fields_and_hashes(self):
        runs = {"workflow_runs": [{"id": 7, "name": "W", "actor": {"login": "someone"}}]}
        jobs = {"jobs": [{"run_id": 7, "name": "b", "labels": [], "conclusion": "success", "runner_name": "r",
                          "started_at": "2026-01-01T00:00:00Z", "completed_at": "2026-01-01T00:00:05Z"},
                         {"run_id": 7, "name": "a", "labels": ["ubuntu-latest", "x"], "conclusion": "failure",
                          "started_at": "2026-01-01T00:00:01Z", "completed_at": "2026-01-01T00:00:02Z"}]}
        with tempfile.TemporaryDirectory() as d:
            json.dump(runs, open(os.path.join(d, "runs.json"), "w"))
            json.dump(jobs, open(os.path.join(d, "jobs.7.json"), "w"))
            code, out, _ = run("--extract", d)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(sorted(data["raw_files"]), ["jobs.7.json", "runs.json"])
        self.assertEqual([(j["job"], j["label"], j["workflow"]) for j in data["jobs"]],
                         [("a", "ubuntu-latest", "W"), ("b", None, "W")])
        self.assertEqual(data["runs"], 1)
        self.assertNotIn("someone", out)
        self.assertNotIn("runner_name", out)


if __name__ == "__main__":
    unittest.main()
