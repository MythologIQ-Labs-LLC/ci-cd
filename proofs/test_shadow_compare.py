"""Check observed-arm transfer and adverse controls offline."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

from shadow_compare import compare, observe


class ShadowComparison(unittest.TestCase):
    def test_observations(self):
        old, new = observe("incumbent"), observe("candidate")
        self.assertEqual(compare(old, new), {"differences": ["cancelled", "failed", "missing"], "transfer": "hold"})
        self.assertEqual(compare(old, old), {"differences": [], "transfer": "not_authorized"})
        for report in ({}, {**old, "extra": True}, {**old, "missing": 0}, None):
            with self.subTest(report=report), self.assertRaises(ValueError):
                compare(old, report)

    def test_cli_consumes_arm_outputs(self):
        path = str(Path(__file__).with_name("shadow_compare.py"))
        for flags in ([], ["-O"]):
            with self.subTest(flags=flags):
                cmd = [sys.executable, *flags, path]
                old = subprocess.check_output([*cmd, "incumbent"], text=True)
                new = subprocess.check_output([*cmd, "candidate"], text=True)
                env = {**os.environ, "INCUMBENT": old, "CANDIDATE": new}
                result = subprocess.run([*cmd, "compare"], env=env, text=True, capture_output=True, check=True)
                self.assertEqual(json.loads(result.stdout)["transfer"], "hold")
                env["CANDIDATE"] = old
                result = subprocess.run([*cmd, "compare"], env=env, text=True, capture_output=True, check=True)
                self.assertEqual(json.loads(result.stdout)["transfer"], "not_authorized")
                for invalid in ("{}", "not-json"):
                    env["CANDIDATE"] = invalid
                    result = subprocess.run([*cmd, "compare"], env=env, text=True, capture_output=True)
                    self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
