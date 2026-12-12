"""Offline regression checks for the constructed demonstrations."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FAULTS = {
    "assurance": ("gate", "lambda *a: True"),
    "routing": ("route", "lambda *a: 'docs'"),
    "invalidation": ("closure", "lambda *a: set()"),
    "batching": ("batch_cost", "lambda *a: 0"),
    "retry": ("retry", "lambda *a: ('success', 1)"),
    "reuse": ("reusable", "lambda *a: True"),
    "artifact": ("digest", "lambda *a: 'constant'"),
    "equivalence": ("digest", "lambda *a: 'constant'"),
    "recovery": ("recovery", "lambda *a: True"),
    "idempotency": ("commit_effect", "lambda *a: 'applied'"),
    "capacity": ("admit", "lambda *a: True"),
    "authority": ("authority", "lambda *a: True"),
    "migration": ("transfer", "lambda *a: ('eligible_for_review', [])"),
}
EXPECTED = HERE / "results" / "patterns.json"
# Source-level defects applied to disposable copies; each must fail in both modes.
SOURCE_DEFECTS = {
    "retry_budget_overrun": ("outcomes[:budget]", "outcomes[:budget + 1]"),
    "retry_count_ignores_history": ("min(len(outcomes), budget)", "budget"),
    "batch_guard_disabled": ("if min(n, group) <= 0:", "if min(n, group) < 0:"),
    "admit_rejects_single_unit": ("requested > 0", "requested > 1"),
    "closure_reports_wrong_count": ("\"known_closure\": len(closure([\"source\"], graph, True))", "\"known_closure\": 6"),
    "permissive_transfer": ("return (\"investigate_before_transfer\" if differences", "return (\"investigate_before_transfer\" if False"),
}


def invoke(flags, *args):
    return subprocess.run([sys.executable, *flags, *args], cwd=HERE,
                          capture_output=True, text=True, timeout=15)


class PatternChecks(unittest.TestCase):
    def test_positive_output_parity(self):
        results = []
        for flags in ([], ["-O"]):
            with self.subTest(flags=flags):
                run = invoke(flags, "patterns.py", "all")
                self.assertEqual(run.returncode, 0, run.stderr)
                result = json.loads(run.stdout)
                self.assertEqual(set(result), set(FAULTS))
                results.append(result)
        self.assertEqual(results[0], results[1])
        retained = json.loads(EXPECTED.read_text(encoding="utf-8"))
        self.assertEqual(results[0], retained)

    def test_source_defects_fail_in_both_modes(self):
        source = (HERE / "patterns.py").read_text(encoding="utf-8")
        retained = json.loads(EXPECTED.read_text(encoding="utf-8"))
        for name, (old, new) in SOURCE_DEFECTS.items():
            self.assertEqual(source.count(old), 1, name)
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "patterns.py").write_text(source.replace(old, new), encoding="utf-8")
                for flags in ([], ["-O"]):
                    with self.subTest(defect=name, flags=flags):
                        run = subprocess.run([sys.executable, *flags, "patterns.py", "all"], cwd=tmp,
                                             capture_output=True, text=True, timeout=15)
                        detected = run.returncode != 0 or json.loads(run.stdout) != retained
                        self.assertTrue(detected, name)

    def test_injected_faults_fail_in_both_modes(self):
        for name, (symbol, replacement) in FAULTS.items():
            for flags in ([], ["-O"]):
                with self.subTest(name=name, flags=flags):
                    code = (f"import patterns; patterns.{symbol} = {replacement}; "
                            f"patterns.run({name!r})")
                    run = invoke(flags, "-c", code)
                    self.assertNotEqual(run.returncode, 0, run.stdout)
                    self.assertIn("AssertionError", run.stderr)


if __name__ == "__main__":
    unittest.main()
