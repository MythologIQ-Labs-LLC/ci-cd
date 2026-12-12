"""Regression tests for R13 (test-selection mechanisms on matched changes).

The oracle below is written out by hand from the pre-registration on issue 18;
it is not imported from the module.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F

import mechanism_comparison as mc

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "mechanism_comparison.py")
C, FM, PL = "test_core.py", "test_fmt.py", "test_plugins.py"
ALL = [C, FM, PL]

FAILS = {"C1": [], "C2": [C, FM], "C3": [FM], "C4": [PL], "C5": [FM], "C6": [], "C7": [], "C8": [PL], "C9": []}
# Selections worked by hand from each mechanism's rule.
SELECT = {
    "F": {c: ALL for c in FAILS},
    "P": dict({c: ALL for c in FAILS}, C1=[]),
    "IN": {"C1": [], "C2": [C, FM], "C3": [FM], "C4": [], "C5": [], "C6": [C, FM], "C7": [C], "C8": [PL],
           "C9": [C, FM]},
    "IG": {"C1": [], "C2": ALL, "C3": [FM, PL], "C4": [PL], "C5": ALL, "C6": ALL, "C7": [C], "C8": [PL],
           "C9": ALL},
    "CN": {"C1": [], "C2": [C, FM], "C3": [FM], "C4": [PL], "C5": [], "C6": [C, FM], "C7": [C], "C8": [],
           "C9": [C, FM]},
    "CG": {"C1": [], "C2": [C, FM], "C3": [FM], "C4": [PL], "C5": ALL, "C6": [C, FM], "C7": [C], "C8": [PL],
           "C9": [C, FM]},
}
RUNS = {"F": 27, "P": 24, "IN": 9, "IG": 17, "CN": 9, "CG": 13}
MISSES = {"F": [], "P": [], "IN": ["C4", "C5"], "IG": [], "CN": ["C5", "C8"], "CG": []}
# Cost: untraced run 1; traced run k = 2, including the three baseline traces.
COST = {"F": "27", "P": "24", "IN": "9", "IG": "17", "CN": "24", "CG": "32"}


class Fixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obs = mc.execute()

    def test_suite_failures_match_hand_oracle(self):
        self.assertEqual({c: r["fails"] for c, r in self.obs["changes"].items()}, FAILS)

    def test_selections_match_hand_derivation(self):
        for m, rows in SELECT.items():
            for change, expected in rows.items():
                self.assertEqual(self.obs["changes"][change]["selected"][m], expected, (m, change))

    def test_coverage_and_imports_as_built(self):
        self.assertEqual(self.obs["coverage"], {
            C: ["pkg/__init__.py", "pkg/core.py", C],
            FM: ["pkg/__init__.py", "pkg/core.py", "pkg/fmt.py", FM],
            PL: ["pkg/__init__.py", "pkg/extra.py", "pkg/plugins.py", PL]})
        self.assertEqual(self.obs["dynamic"], ["pkg/plugins.py"])
        self.assertEqual(self.obs["imports"][FM], ["pkg/__init__.py", "pkg/fmt.py"])
        self.assertNotIn("pkg/extra.py", self.obs["imports"][PL])

    def test_evaluation(self):
        ev = mc.evaluate(self.obs)
        self.assertEqual(ev["runs"], RUNS)
        self.assertEqual(ev["misses"], MISSES)
        self.assertEqual(ev["cost"], COST)
        self.assertEqual(ev["eligible"], ["CG", "F", "IG", "P"])
        self.assertEqual(ev["escapes_all"], ["C9"])
        self.assertEqual(ev["winner"], ["IG"])
        self.assertEqual(ev["break_even_k"], "17/16")
        self.assertEqual(sorted(ev["not_assessed"]), ["build-graph dependency inference",
                                                       "hosted test-impact service", "provider-native path filters"])

    def test_break_even_is_where_cg_ties_ig(self):
        k = F(17, 16)
        self.assertEqual((13 + 3) * k, 17)

    def test_planted_defects_each_change_the_verdict(self):
        expected = {
            "oracle_from_incumbent": ("escapes_all", []),
            "unassessed_scored_zero": ("winner", ["build-graph dependency inference",
                                                  "hosted test-impact service", "provider-native path filters"]),
            "rank_by_cost_only": ("winner", ["CN", "IN"]),
            "ignore_trace_overhead": ("winner", ["CG"]),
        }
        self.assertEqual(set(expected), set(mc.DEFECTS))
        for defect, (key, value) in expected.items():
            ev = mc.evaluate(self.obs, defect)
            self.assertEqual(ev[key], value, defect)
        self.assertEqual(mc.evaluate(self.obs, "ignore_trace_overhead")["cost"]["CG"], "16")

    def test_any_miss_makes_ineligible_even_when_cheapest(self):
        obs = json.loads(json.dumps(self.obs))
        obs["changes"]["C2"]["selected"]["IG"] = [C]  # still catches C2 (core fails)
        self.assertEqual(mc.evaluate(obs)["misses"]["IG"], [])
        obs["changes"]["C3"]["selected"]["IG"] = [PL]  # now misses C3
        ev = mc.evaluate(obs)
        self.assertEqual(ev["misses"]["IG"], ["C3"])
        self.assertEqual(ev["winner"], ["P"])

    def test_missed_fault_needs_suite_detection(self):
        obs = json.loads(json.dumps(self.obs))
        for m in mc.MECHANISMS:
            obs["changes"]["C9"]["selected"][m] = []
        self.assertTrue(all("C9" not in v for v in mc.evaluate(obs)["misses"].values()))


class Mechanics(unittest.TestCase):
    def test_closure_follows_edges(self):
        self.assertEqual(mc.closure({"a": {"b"}, "b": {"c"}, "c": set()}, "a"), {"a", "b", "c"})
        self.assertEqual(mc.closure({"a": {"b"}, "b": {"a"}}, "a"), {"a", "b"})

    def test_module_of(self):
        self.assertEqual(mc.module_of("pkg/core.py"), "pkg.core")
        self.assertEqual(mc.module_of("pkg/__init__.py"), "pkg")

    def test_unknown_mechanism_refused(self):
        with self.assertRaises(RuntimeError):
            mc.select("X", [], {}, set(), {}, None)

    def test_guards_on_non_code_and_missing_record(self):
        cov = {C: {"pkg/core.py"}, FM: {"pkg/fmt.py"}, PL: {"pkg/plugins.py"}}
        self.assertEqual(mc.select("CG", ["pkg/data.txt"], {}, set(), cov, None), set(ALL))
        self.assertEqual(mc.select("CN", ["pkg/data.txt"], {}, set(), cov, None), set())
        self.assertEqual(mc.select("CG", ["pkg/core.py"], {}, set(), cov, PL), {C, PL})
        self.assertEqual(mc.select("IG", ["pkg/data.txt"], {}, set(), cov, None), set(ALL))
        self.assertEqual(mc.select("P", ["docs/a.md", "pkg/core.py"], {}, set(), cov, None), set(ALL))
        self.assertEqual(mc.select("P", ["docs/a.md"], {}, set(), cov, None), set())

    def test_dynamic_import_detected_in_both_forms(self):
        with tempfile.TemporaryDirectory() as root:
            mc.write(root, {"a.py": "import importlib\nimportlib.import_module('b')\n", "c.py": "__import__('b')\n",
                            "d.py": "from a import x\n"})
            edges, dynamic = mc.import_graph(root)
        self.assertEqual(dynamic, {"a.py", "c.py"})
        self.assertEqual(edges["d.py"], {"a.py"})


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, timeout=300)

    def test_default_exit_zero_and_defect_exit_one(self):
        p = self.run_cli()
        self.assertEqual(p.returncode, 0, p.stderr)
        out = json.loads(p.stdout)
        self.assertEqual(out["deviations"], [])
        self.assertIn("not independent", out["independence"])
        q = self.run_cli("rank_by_cost_only")
        self.assertEqual(q.returncode, 1)
        self.assertEqual(json.loads(q.stdout)["evaluation"]["winner"], ["CN", "IN"])

    def test_bad_arguments_refused(self):
        self.assertNotEqual(self.run_cli("bogus").returncode, 0)
        self.assertNotEqual(self.run_cli("--measure", "x").returncode, 0)
        two = self.run_cli("rank_by_cost_only", "rank_by_cost_only")
        self.assertNotEqual(two.returncode, 0)
        self.assertIn("usage", two.stderr)
        self.assertEqual(two.stdout, "")

    def test_measure_cli_exits_zero(self):
        p = self.run_cli("--measure")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout)["break_even_k"], "17/16")

    def test_measure_is_labelled_machine_dependent(self):
        out = mc.measure(repeats=1)
        self.assertEqual(out["repeats"], 1)
        self.assertIn("machine-dependent", out["note"])
        self.assertGreater(out["plain_median"], 0)
        self.assertGreater(out["traced_median"], 0)


if __name__ == "__main__":
    unittest.main()
