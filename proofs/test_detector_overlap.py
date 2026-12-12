"""Regression tests for the R04 detector-overlap experiment.

REGISTERED is copied from the pre-registration on issue #9 and must not be
edited to match a run.
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

import detector_overlap as do

HERE = Path(__file__).resolve().parent
EXPECTED = HERE / "results" / "detector-overlap.json"

# portfolio: (missed faulty, refused legitimate, missed by variant)
REGISTERED = {
    "K1-full": (0, 0, {}),
    "K2-duplicate": (179, 0, {"F1-upper-bound": 69, "F2-lower-bound": 81, "F4-swapped": 29}),
    "K3-simplified": (0, 0, {}),
    "K4-reference": (0, 0, {}),
    "K5-oracle-error": (81, 244, {"F2-lower-bound": 81}),
}
REGISTERED_ACTIVE = {"F0-correct": 0, "F1-upper-bound": 69, "F2-lower-bound": 81, "F3-equality": 150,
                     "F4-swapped": 135, "F5-missing": 15}
REGISTERED_REMOVALS = {"ref": 0, "eq": 0, "bounds": 0, "ref-bounds": 179, "ref-eq": 190}


class Registered(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = do.run()

    def test_roster_matches_registration(self):
        rows = do.evaluate(do.PORTFOLIOS["K4-reference"])
        active = {v: sum(r["faulty"] for r in rows if r["variant"] == v) for v in do.PRODUCERS}
        self.assertEqual(active, REGISTERED_ACTIVE)
        self.assertEqual(len(rows), 900)

    def test_portfolios_match_registration(self):
        observed = {name: (s["missed"], s["refused_legitimate"], s["missed_by_variant"])
                    for name, s in self.report["portfolios"].items() if name in REGISTERED}
        self.assertEqual(observed, REGISTERED)

    def test_common_mode_false_success_and_legitimate_simplification(self):
        k1 = do.evaluate(do.PORTFOLIOS["K1-full"])
        k3 = do.evaluate(do.PORTFOLIOS["K3-simplified"])
        self.assertEqual([r["decision"] for r in k1], [r["decision"] for r in k3])
        k2 = self.report["portfolios"]["K2-duplicate"]
        self.assertGreater(k2["missed"], 0)
        self.assertEqual(k2["refused_legitimate"], 0)

    def test_no_green_without_a_mandatory_result(self):
        skipped = self.report["portfolios"]["K3-bounds-skipped"]
        self.assertEqual(skipped["held_unknown"], 900)
        self.assertEqual(skipped["missed"], 0)

    def test_missing_producer_output_is_held_by_error_not_by_a_finding(self):
        for name in REGISTERED:
            self.assertEqual(self.report["portfolios"][name]["held_by_error_only"], 15, name)

    def test_removals_from_full(self):
        self.assertEqual({k: v for k, v in self.report["removal_from_full"].items() if k in REGISTERED_REMOVALS},
                         REGISTERED_REMOVALS)

    def test_truth_satisfies_specification(self):
        for n, d in do.DOMAIN:
            q, r = do.truth(n, d)
            self.assertTrue(n == d * q + r and 0 <= r < d)

    def test_cli_matches_retained_output_in_both_modes(self):
        expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
        for flags in ([], ["-O"]):
            out = subprocess.run([sys.executable, *flags, str(HERE / "detector_overlap.py")],
                                 capture_output=True, text=True, check=True).stdout
            self.assertEqual(json.loads(out), expected, flags)


def missing_counts_as_pass(outcomes, configured):
    return "admit" if all(outcomes.get(n, do.PASS) == do.PASS for n in configured) else "hold"


def error_counts_as_pass(outcomes, configured):
    if any(n not in outcomes for n in configured):
        return "hold-unknown"
    return "admit" if all(outcomes[n] in (do.PASS, do.ERROR) for n in configured) else "hold"


class PlantedDefects(unittest.TestCase):
    def missed(self, configured, skipped=(), **kw):
        return do.summarize(do.evaluate(configured, skipped, **kw), configured)["missed"]

    def test_gate_treating_missing_outcome_as_pass(self):
        self.assertEqual(self.missed(("eq", "bounds"), ("bounds",), gate_fn=missing_counts_as_pass), 179)

    def test_gate_treating_error_as_pass(self):
        self.assertEqual(self.missed(do.PORTFOLIOS["K1-full"], gate_fn=error_counts_as_pass), 15)

    def test_bounds_with_inclusive_upper_limit(self):
        detectors = dict(do.DETECTORS, bounds=do.detector(lambda n, d, q, r: 0 <= r <= d))
        self.assertGreater(self.missed(do.PORTFOLIOS["K3-simplified"], detectors=detectors), 0)

    def test_reference_replaced_by_rounding_up_reference(self):
        detectors = dict(do.DETECTORS, ref=do.DETECTORS["ref_bad"])
        summary = do.summarize(do.evaluate(do.PORTFOLIOS["K4-reference"], detectors=detectors), ("ref",))
        self.assertGreater(summary["missed"] + summary["refused_legitimate"], 0)


if __name__ == "__main__":
    unittest.main()
