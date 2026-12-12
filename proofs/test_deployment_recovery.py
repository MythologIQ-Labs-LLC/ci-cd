"""Regression tests for R10 (deployment, operational acceptance and verified recovery).

The oracle below is written out by hand from the pre-registration on issue 15
and its amendment; it is not imported from the module.
"""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest

import deployment_recovery as dr

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "deployment_recovery.py")

ORACLE = {
    "D1": ("deployed and observed", 320, 15360),
    "D2": ("recovered", 215, 10105),
    "D3": ("not recovered", 30, 670),
    "D4": ("rollback failed, not recovered", 210, 9900),
    "D5": ("recovered, then deployed and observed", 515, 25255),
    "D6": ("delivered, not deployed", 20, 210),
    "D7": ("deployed, not verified", 320, 15360),
    "D8a": ("not recovered", 220, 10320),
    "D8b": ("recovered", 120, 5260),
}


class Oracle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["case"]: r for r in dr.run_all()}

    def test_module_registration_equals_the_hand_oracle(self):
        self.assertEqual(dr.REGISTERED, ORACLE)

    def test_every_case_matches_the_hand_oracle(self):
        for case, expected in ORACLE.items():
            r = self.rows[case]
            self.assertEqual((r["disposition"], r["readback"]["rows"], r["readback"]["sum"]), expected, case)

    def test_canary_exposure_and_errors(self):
        canary = self.rows["D2"]["stages"][0]
        self.assertEqual((canary["weight"], canary["candidate_requests"], canary["errors"]), (10, 10, 5))
        self.assertEqual(self.rows["D3"]["stages"][0]["errors"], 90)
        self.assertEqual(self.rows["D3"]["stages"][0]["candidate_errors"], 0)
        self.assertEqual(self.rows["D3"]["stages"][1]["errors"], 100)
        self.assertEqual(self.rows["D4"]["stages"][1]["errors"], 5)

    def test_integrity_and_data_loss(self):
        self.assertEqual(self.rows["D8a"]["stages"][0]["errors"], 0)
        self.assertEqual(self.rows["D8a"]["stages"][0]["corrupt"], 10)
        self.assertEqual(self.rows["D8a"]["readback"]["corrupt"], 10)
        self.assertEqual(self.rows["D8b"]["readback"]["corrupt"], 0)
        self.assertEqual(self.rows["D8b"]["lost_legitimate_writes"], 90)

    def test_a_green_job_does_not_certify(self):
        d6 = self.rows["D6"]
        self.assertEqual(d6["jobs"], {"deploy": 0})
        self.assertFalse(d6["deployed"])
        self.assertEqual((d6["readback"]["candidate"], d6["readback"]["weight"]), (None, 0))
        d4 = self.rows["D4"]
        self.assertEqual(d4["jobs"]["rollback"], 0)
        self.assertFalse(d4["recovered"])
        self.assertEqual(d4["readback"]["weight"], 10)

    def test_missing_observation_holds(self):
        d7 = self.rows["D7"]
        self.assertEqual(d7["stages"][-1]["observed"], 99)
        self.assertTrue(d7["deployed"])
        self.assertFalse(d7["observed"])

    def test_halt_points(self):
        self.assertEqual({c: r["halted_at"] for c, r in self.rows.items()},
                         dict(D1=None, D2=10, D3=10, D4=10, D5=10, D6=None, D7=100, D8a=10, D8b=10))


class PlantedDefects(unittest.TestCase):
    def flipped(self, defect):
        return {f.split(":")[0] for f in dr.deviations(dr.run_all(defect))}

    def test_exit_status_certification_is_caught(self):
        self.assertTrue({"D4", "D6"} <= self.flipped("trust_exit_status"))

    def test_candidate_only_gate_is_caught(self):
        self.assertIn("D3", self.flipped("gate_candidate_only"))

    def test_route_only_recovery_is_caught(self):
        self.assertEqual(self.flipped("route_only_recovery"), {"D3", "D8a"})

    def test_missing_as_zero_is_caught(self):
        self.assertEqual(self.flipped("missing_as_zero"), {"D7"})

    def test_no_integrity_readback_is_caught(self):
        self.assertEqual(self.flipped("no_integrity"), {"D8a", "D8b"})


class Guards(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "t.db")
        dr.create_target(self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_readback_cannot_write(self):
        db = sqlite3.connect(f"file:{self.path}?mode=ro", uri=True)
        with self.assertRaises(sqlite3.OperationalError):
            db.execute("UPDATE routing SET weight = 100")
        db.close()
        self.assertEqual(dr.readback(self.path)["weight"], 0)

    def test_rollback_without_prior_artifact_leaves_route_and_exits_zero(self):
        db = sqlite3.connect(self.path)
        with db:
            db.execute("DELETE FROM artifacts")
            db.execute("UPDATE routing SET candidate = 'v2', weight = 10")
        db.close()
        run = dr.Run(self.path)
        self.assertEqual(run.rollback(), 0)
        self.assertEqual(dr.readback(self.path)["weight"], 10)

    def test_incomplete_stage_does_not_pass(self):
        run = dr.Run(self.path)
        result = run.stage(drop=(7,))
        self.assertEqual((result["observed"], result["complete"], result["passed"]), (99, False, False))

    def test_corrupt_row_is_found_by_readback(self):
        db = sqlite3.connect(self.path)
        with db:
            db.execute("UPDATE orders SET amount = 99 WHERE id = 3")
        db.close()
        self.assertEqual(dr.readback(self.path)["corrupt"], 1)

    def test_deviations_report_a_wrong_case(self):
        row = dict(case="D1", disposition="deployed, not verified", readback=dict(rows=320, sum=15360))
        self.assertEqual(len(dr.deviations([row])), 1)

    def test_unknown_argument_is_refused(self):
        with self.assertRaises(RuntimeError):
            dr.main(["deploy-for-real"])


class Cli(unittest.TestCase):
    def test_output_is_identical_in_normal_and_optimized_mode(self):
        outs = []
        for flags in ([], ["-O"]):
            p = subprocess.run([sys.executable, *flags, SCRIPT], capture_output=True, text=True, timeout=120)
            self.assertEqual(p.returncode, 0, p.stderr[-2000:])
            outs.append(json.loads(p.stdout))
        self.assertEqual(outs[0], outs[1])
        self.assertEqual(outs[0]["deviations"], [])

    def test_a_planted_defect_exits_non_zero(self):
        p = subprocess.run([sys.executable, SCRIPT, "no_integrity"], capture_output=True, text=True, timeout=120)
        self.assertEqual(p.returncode, 1)
        report = json.loads(p.stdout)
        self.assertEqual(report["defect"], "no_integrity")
        self.assertEqual([d.split(":")[0] for d in report["deviations"]], ["D8a", "D8b"])


if __name__ == "__main__":
    unittest.main()
