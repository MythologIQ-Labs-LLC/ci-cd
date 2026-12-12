"""Regression tests for the R05 cadence-treatment simulator.

ORACLE holds the hand-derived cells pre-registered on issue #10; they were
worked out by hand before the simulator existed and must not be edited to
match a run.
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

import cadence_treatments as ct

HERE = Path(__file__).resolve().parent
EXPECTED = HERE / "results" / "cadence-treatments.json"

# (workload, setup, capacity, treatment, policy):
#   (work, discarded work, makespan, mean latency, mean wait, delivered, held, superseded)
ORACLE = {
    ("W2-bursty-clean", 10, 1, "serial", "cancel"): (96, 0, 96, 54, 42, 8, 0, 0),
    ("W2-bursty-clean", 10, 1, "batch4", "cancel"): (36, 0, 36, 27, 9, 8, 0, 0),
    ("W2-bursty-clean", 10, 3, "speculative", "cancel"): (96, 0, 36, 22.5, 10.5, 8, 0, 0),
    ("W3-bursty-one-fault", 10, 1, "serial", "cancel"): (96, 0, 96, 54, 42, 7, 1, 0),
    ("W3-bursty-one-fault", 10, 1, "batch4", "cancel"): (84, 0, 84, 66, 51, 7, 1, 0),
    ("W3-bursty-one-fault", 10, 3, "speculative", "cancel"): (108, 12, 36, 25.5, 13.5, 7, 1, 0),
    ("W5-supersession", 10, 1, "serial", "keep"): (108, 12, 108, 28.875, 16.875, 8, 0, 1),
    ("W5-supersession", 10, 1, "serial", "cancel"): (99, 3, 99, 21.0, 9.0, 8, 0, 1),
}
CHAPTER_CLEAN_WORK = {"serial": 96, "batch2": 56, "batch4": 36, "batch8": 26}
FIELDS = ("work", "discarded_work", "makespan", "mean_latency", "mean_wait", "delivered", "held", "superseded")
COMPARED = ("work", "makespan", "mean_latency", "mean_wait", "delivered", "held", "superseded", "discarded_work")


class Oracle(unittest.TestCase):
    def test_hand_derived_cells(self):
        for (w, s, c, t, p), expected in ORACLE.items():
            row = ct.simulate(t, s, c, w, p)
            self.assertEqual(tuple(row[f] for f in FIELDS), expected, (w, s, c, t, p))

    def test_chapter_clean_batching_arithmetic(self):
        for t, work in CHAPTER_CLEAN_WORK.items():
            self.assertEqual(ct.simulate(t, 10, 1, "W2-bursty-clean")["work"], work, t)


class Roster(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cells = ct.run_roster()

    def test_every_treatment_preserves_obligations(self):
        for cell in self.cells:
            for row in cell["rows"]:
                self.assertEqual(row["obligations"], [], (cell["workload"], cell["setup"], cell["capacity"], row["treatment"]))

    def test_conservation(self):
        for cell in self.cells:
            for row in cell["rows"]:
                self.assertEqual(row["offered"], row["delivered"] + row["held"] + row["superseded"])
                self.assertEqual(row["undecided"], 0)

    def test_speculation_without_spare_capacity_is_serial(self):
        for cell in self.cells:
            if cell["capacity"] != 1:
                continue
            rows = {(r["treatment"], r["supersession"]): r for r in cell["rows"]}
            for (t, p), r in rows.items():
                if t == "speculative":
                    serial = rows[("serial", p)]
                    self.assertEqual([r[k] for k in COMPARED], [serial[k] for k in COMPARED], (cell["workload"], cell["setup"]))

    def test_every_cell_reports_a_comparison_without_requiring_a_winner(self):
        for cell in self.cells:
            statuses = {v["status"] for v in cell["comparison"].values()}
            self.assertTrue(statuses <= {"favored", "disfavored"})
            self.assertIn("favored", statuses)

    def test_cli_matches_retained_output_in_both_modes(self):
        expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
        for flags in ([], ["-O"]):
            out = subprocess.run([sys.executable, *flags, str(HERE / "cadence_treatments.py")],
                                 capture_output=True, text=True, check=True).stdout
            self.assertEqual(json.loads(out), expected, flags)


class PlantedDefects(unittest.TestCase):
    CASES = {
        "admit_failed_batch": ("batch4", 10, 1, "W3-bursty-one-fault", "cancel"),
        "keep_stale_prefix": ("speculative", 10, 3, "W3-bursty-one-fault", "cancel"),
        "admit_stale": ("serial", 10, 1, "W5-supersession", "keep"),
        "drop_held": ("serial", 10, 1, "W3-bursty-one-fault", "cancel"),
    }

    def test_each_defect_breaks_an_obligation(self):
        for defect, args in self.CASES.items():
            self.assertEqual(ct.simulate(*args)["obligations"], [], defect)
            self.assertNotEqual(ct.simulate(*args, defect=defect)["obligations"], [], defect)


if __name__ == "__main__":
    unittest.main()


class Guards(unittest.TestCase):
    """Paths the 30-cell roster never exercises, found by mutation testing."""

    def test_prefix_check_catches_a_result_the_hold_failed_to_invalidate(self):
        # Two guards protect a held change's dependants: the hold cancels runs
        # built on it, and completion discards any run whose prefix is not the
        # current base. The roster never reaches the second guard because the
        # first always fires. Disable the first and the second must still hold.
        args = ("speculative", 10, 3, "W3-bursty-one-fault")
        result = ct.simulate(*args, defect="no_hold_invalidation")
        self.assertEqual(result["obligations"], [])
        self.assertEqual(result["admitted"], ct.simulate(*args)["admitted"])

    def test_obligations_flag_an_admission_with_no_run_at_all(self):
        clean = ct.Revision(1, 0, 0, False)
        clean.decision = dict(kind="delivered", time=0, start=None)
        self.assertEqual(ct.obligations([clean], [clean], []),
                         ["1 admitted without a run on its exact prefix"])

