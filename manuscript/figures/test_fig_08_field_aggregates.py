"""Checks for the Chapter 8 field-aggregate figures, including planted changed values.

    python -m unittest discover -s manuscript/figures -p 'test_*.py'
"""
import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build_experiment_figures  # noqa: E402  (registers the helper module for the figure module)
import fig_08_field_aggregates as fig  # noqa: E402

DATA = json.loads((HERE / "data" / "08-field-aggregates.json").read_text())


def changed(path, value):
    data = copy.deepcopy(DATA)
    target = data
    for key in path[:-1]:
        target = target[key]
    target[path[-1]] = value
    return data


class FieldAggregates(unittest.TestCase):
    def test_recorded_values_verify(self):
        fig.verify(DATA)

    def test_figures_are_current(self):
        for output, (_, builder) in fig.FIGURES.items():
            self.assertEqual((HERE / output).read_text(), builder(DATA), output)

    def test_planted_changed_values_stop_the_build(self):
        plants = {
            "B5 aggregate +1 s": changed(["b5", "aggregate_seconds"], 1957),
            "B5 uncovered 2 -> 3 s": changed(["b5", "uncovered_seconds"], 3),
            "B5 peak 17 -> 18": changed(["b5", "peak_overlap"], 18),
            "B7 success seconds +1": None,
            "B7 cancelled measurable 3 -> 4": None,
            "B7 attempts 15 -> 16": changed(["b7", "attempts"], 16),
            "B8 later seconds 5311 -> 5310": changed(["b8", "later_measurable_seconds"], 5310),
            "B8 later invalid 1 -> 0": changed(["b8", "later_invalid_timing"], 0),
        }
        success = copy.deepcopy(DATA)
        success["b7"]["by_conclusion"][3]["measurable_seconds"] += 1
        success["b7"]["measurable_total_seconds"] += 1
        plants["B7 success seconds +1"] = success
        cancelled = copy.deepcopy(DATA)
        cancelled["b7"]["by_conclusion"][1]["measurable"] = 4
        cancelled["b7"]["by_conclusion"][1]["invalid_timing"] = 1
        plants["B7 cancelled measurable 3 -> 4"] = cancelled
        for name, data in plants.items():
            with self.subTest(name), self.assertRaises(SystemExit):
                fig.verify(data)

    def test_changed_public_text_stops_the_build(self):
        companion = fig.COMPANION.read_text()
        for old, new in (("29.57 minutes", "29.52 minutes"), ("23,703 job-seconds", "23,700 job-seconds"),
                         ("| Cancelled | 5 | 0 | 2 | 3 |", "| Cancelled | 5 | 1 | 1 | 3 |")):
            self.assertIn(old, companion)
            with self.subTest(old), self.assertRaises(SystemExit):
                fig.verify(DATA, companion=companion.replace(old, new, 1))

    def test_no_case_labels_in_figures(self):
        for output in fig.FIGURES:
            self.assertNotRegex((HERE / output).read_text(), r"Case [A-Z]\b", output)


if __name__ == "__main__":
    unittest.main()
