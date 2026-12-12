"""Offline regression checks for the constructed demonstrations."""
import json
import subprocess
import sys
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
    "migration": ("product", "lambda *a, **k: []"),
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
