"""Regression tests for R14 (end-to-end example from build to deployment readback).

The oracle below is written out by hand from the pre-registration on issue 19;
it is not imported from the module.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

import end_to_end as e2e

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "end_to_end.py")
ALL5 = ["build", "test", "release", "deploy", "readback"]
V10 = {"version": "1.0", "interface": 2, "total": 399}
V11 = {"version": "1.1", "interface": 2, "total": 399}

ORACLE = {
    "E1": (ALL5, "deployed and verified", V11, True),
    "E2": (["build", "test"], "rejected at test", V10, False),
    "E3": (["build", "test", "release", "deploy"], "refused at deploy: interface not accepted", V10, False),
    "E4": (ALL5 + ["rollback", "readback"], "deployment failed, rolled back", V10, False),
}


class Scenarios(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = e2e.report()

    def test_cases_match_hand_oracle(self):
        self.assertEqual(self.out["deviations"], [])
        for case, (stages, disposition, served, changed) in ORACLE.items():
            got = self.out["cases"][case]
            self.assertEqual(got["stages"], stages, case)
            self.assertEqual(got["disposition"], disposition, case)
            self.assertEqual(got["before"], V10, case)
            self.assertEqual(got["after"], served, case)
            self.assertEqual(got["after_release_changed"], changed, case)

    def test_probe_total_by_hand(self):
        self.assertEqual(2 * 150 + 1 * 99, 399)
        self.assertEqual(e2e.PROBE_TOTAL, 399)


class PlantedDefects(unittest.TestCase):
    def check(self, defect, case, stages, disposition, served):
        got = e2e.run_case(case, defect)
        self.assertEqual((got["stages"], got["disposition"]), (stages, disposition), defect)
        self.assertEqual(got["after"] and got["after"]["version"], served, defect)

    def test_trust_exit_status_certifies_a_broken_target(self):
        self.check("trust_exit_status", "E4", ["build", "test", "release", "deploy"], "deployed and verified", None)

    def test_deploy_on_test_failure(self):
        self.check("deploy_on_test_failure", "E2", ALL5 + ["rollback", "readback"], "deployment failed, rolled back",
                   "1.0")

    def test_skip_interface_check(self):
        self.check("skip_interface_check", "E3", ALL5 + ["rollback", "readback"], "deployment failed, rolled back",
                   "1.0")

    def test_no_rollback_leaves_target_broken(self):
        self.check("no_rollback", "E4", ALL5, "deployment failed, not recovered", None)

    def test_defects_named(self):
        self.assertEqual(set(e2e.DEFECTS), {"trust_exit_status", "deploy_on_test_failure", "skip_interface_check",
                                            "no_rollback"})


class Mechanics(unittest.TestCase):
    def test_build_is_reproducible_and_excludes_tests(self):
        with tempfile.TemporaryDirectory() as root:
            a, b = os.path.join(root, "a.pyz"), os.path.join(root, "b.pyz")
            self.assertEqual(e2e.build(e2e.BASELINE, a), e2e.build(e2e.BASELINE, b))
            import zipfile
            names = zipfile.ZipFile(a).namelist()
        self.assertNotIn("tests/test_pricing.py", names)
        self.assertIn("__main__.py", names)

    def test_tests_run_against_artifact_not_source(self):
        with tempfile.TemporaryDirectory() as root:
            art = os.path.join(root, "app.pyz")
            e2e.build(e2e.source("1.0", expr="qty + price"), art)
            # good tests, broken artifact: must fail
            self.assertFalse(e2e.test_artifact(art, e2e.BASELINE, os.path.join(root, "w1")))
            e2e.build(e2e.BASELINE, art)
            self.assertTrue(e2e.test_artifact(art, e2e.BASELINE, os.path.join(root, "w2")))

    def test_readback_requires_digest_version_interface_and_total(self):
        with tempfile.TemporaryDirectory() as root:
            target, work = os.path.join(root, "t"), os.path.join(root, "w")
            os.makedirs(target)
            os.makedirs(work)
            art = os.path.join(work, "app.pyz")
            d = e2e.build(e2e.BASELINE, art)
            rel = dict(version="1.0", interface=2, digest=d)
            e2e.deploy(art, rel, target, False)
            self.assertTrue(e2e.readback_ok(target, rel))
            for bad in (dict(rel, digest="0" * 64), dict(rel, version="1.1")):
                self.assertFalse(e2e.readback_ok(target, bad))

    def test_empty_target_serves_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertIsNone(e2e.serving(root))

    def test_failed_first_deploy_has_nothing_to_roll_back_to(self):
        with tempfile.TemporaryDirectory() as root:
            target, work = os.path.join(root, "t"), os.path.join(root, "w")
            os.makedirs(target)
            os.makedirs(work)
            stages, disposition = e2e.pipeline(e2e.BASELINE, target, work, truncate=True)
            self.assertEqual(disposition, "deployment failed, nothing to roll back to")
            self.assertIsNone(e2e.serving(target))

    def test_redeploying_the_serving_release_keeps_it_intact(self):
        # Codex review on PR 42: redeploying the release the target already serves must not
        # overwrite the copy that rollback restores. A faulty copy step on the retry is moot,
        # because the verified release on the target is reused, not rewritten.
        with tempfile.TemporaryDirectory() as root:
            target, work = os.path.join(root, "t"), os.path.join(root, "w")
            os.makedirs(target)
            os.makedirs(work)
            e2e.seed(target, work)
            v11 = e2e.SCENARIOS["E1"][1]
            self.assertEqual(e2e.pipeline(v11, target, work)[1], "deployed and verified")
            first = e2e.serving(target)
            stages, disposition = e2e.pipeline(v11, target, work, truncate=True)
            self.assertEqual((stages, disposition), (ALL5, "deployed and verified"))
            self.assertEqual(e2e.serving(target), first)
            self.assertEqual(first["output"], V11)

    def test_corrupt_release_copy_is_replaced_not_reused(self):
        # A failed copy leaves a bad file under the release name; a clean redeploy of the
        # same artifact must replace it rather than trust the name.
        with tempfile.TemporaryDirectory() as root:
            target, work = os.path.join(root, "t"), os.path.join(root, "w")
            os.makedirs(target)
            os.makedirs(work)
            e2e.seed(target, work)
            v11 = e2e.SCENARIOS["E1"][1]
            self.assertEqual(e2e.pipeline(v11, target, work, truncate=True)[1], "deployment failed, rolled back")
            self.assertEqual(e2e.pipeline(v11, target, work)[1], "deployed and verified")
            self.assertEqual(e2e.serving(target)["output"], V11)
            self.assertFalse(any(n.endswith(".staging") for n in os.listdir(os.path.join(target, "releases"))))

    def test_run_artifact_handles_garbage(self):
        with tempfile.TemporaryDirectory() as root:
            p = os.path.join(root, "x.py")
            with open(p, "w") as f:
                f.write("print('not json')\n")
            self.assertIsNone(e2e.run_artifact(p))


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, timeout=300)

    def test_default_exit_zero(self):
        p = self.run_cli()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout)["deviations"], [])

    def test_defect_exits_one(self):
        p = self.run_cli("no_rollback")
        self.assertEqual(p.returncode, 1)
        self.assertEqual(json.loads(p.stdout)["cases"]["E4"]["disposition"], "deployment failed, not recovered")

    def test_bad_arguments_refused(self):
        for args in (["bogus"], ["no_rollback", "no_rollback"]):
            p = self.run_cli(*args)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("usage", p.stderr)
            self.assertEqual(p.stdout, "")


if __name__ == "__main__":
    unittest.main()
