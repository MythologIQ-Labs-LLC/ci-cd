"""R08 regression suite. Expectations are the cells pre-registered on issue 13,
written here as literals, not computed."""
import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline_retries as pr  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

# (scenario, policy, route): expected fields
ORACLE = {
    ("S1-clean", "blind", "parallel"): dict(outcome="delivered", makespan=12, occupancy=24, attempts=5, effects=1),
    ("S1-clean", "blind", "serial"): dict(makespan=24),
    ("S2-transient", "none", "parallel"): dict(outcome="rejected", false_failure=True, makespan=10, occupancy=22),
    ("S2-transient", "classified", "parallel"): dict(outcome="delivered", makespan=18, occupancy=30, attempts=6),
    ("S2-transient", "classified", "serial"): dict(makespan=30, occupancy=30),
    ("S3-flaky-defect", "blind", "parallel"): dict(outcome="delivered", false_success=True, makespan=18, effects=1),
    ("S3-flaky-defect", "classified", "parallel"): dict(outcome="rejected", makespan=10, occupancy=22),
    ("S4-deterministic-defect", "blind", "parallel"): dict(outcome="rejected", makespan=22, occupancy=34),
    ("S4-deterministic-defect", "classified", "parallel"): dict(outcome="rejected", makespan=10, occupancy=22),
    ("S5-outage", "classified", "parallel"): dict(outcome="rejected", false_failure=True, makespan=22, occupancy=34),
    ("S5-outage", "none", "parallel"): dict(outcome="rejected", makespan=10, occupancy=22),
    ("S6-lost-ack", "classified", "parallel"): dict(outcome="delivered", effects=2, duplicate_effects=1, makespan=14),
    ("S6-lost-ack", "classified-idempotent", "parallel"): dict(outcome="delivered", effects=1, makespan=14),
    ("S6-lost-ack", "none", "parallel"): dict(outcome="unacknowledged-effect", effects=1, makespan=12),
    ("S7-misreported-defect", "classified", "parallel"): dict(outcome="delivered", false_success=True, makespan=18),
    ("S7-misreported-defect", "none", "parallel"): dict(outcome="rejected", makespan=10),
    ("S7-misreported-defect", "review", "parallel"): dict(outcome="held"),
    ("S2-transient", "review", "parallel"): dict(outcome="held"),
}


def pick(row, expected):
    return {k: row[k] for k in expected}


class Oracle(unittest.TestCase):
    def test_hand_derived_cells(self):
        for key, expected in ORACLE.items():
            row = pr.simulate(*key)
            self.assertEqual(pick(row, expected), expected, key)
            self.assertEqual(row["invariants"], [], key)


class Roster(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = pr.run_roster()

    def test_invariants_hold_in_every_row(self):
        for r in self.rows:
            self.assertEqual(r["invariants"], [], (r["scenario"], r["policy"], r["route"]))

    def test_terminal_failures_are_never_retried_into_success_outside_blind(self):
        for r in self.rows:
            if r["scenario"] in ("S3-flaky-defect", "S4-deterministic-defect") and r["policy"] != "blind":
                self.assertFalse(r["false_success"], (r["scenario"], r["policy"], r["route"]))

    def test_idempotent_publish_never_repeats_its_effect(self):
        for r in self.rows:
            if r["policy"] in ("classified-idempotent", "review"):
                self.assertLessEqual(r["effects"], 1, (r["scenario"], r["route"]))

    def test_no_policy_both_completes_and_never_masks(self):
        # The registered shape: every policy either masks a defect or fails to
        # deliver some clean change, on both routes.
        for p in pr.POLICIES:
            mine = [r for r in self.rows if r["policy"] == p]
            masks = any(r["false_success"] for r in mine)
            misses = any(not r["defective"] and r["outcome"] != "delivered" for r in mine)
            self.assertTrue(masks or misses, p)

    def test_serial_and_parallel_routes_agree_on_outcome_and_effects(self):
        for s in pr.SCENARIOS:
            for p in pr.POLICIES:
                a, b = pr.simulate(s, p, "parallel"), pr.simulate(s, p, "serial")
                self.assertEqual((a["outcome"], a["effects"]), (b["outcome"], b["effects"]), (s, p))
                self.assertGreaterEqual(b["makespan"], a["makespan"], (s, p))


class Cli(unittest.TestCase):
    def test_cli_matches_retained_output_in_both_modes(self):
        expected = json.load(open(os.path.join(HERE, "results", "pipeline-retries.json")))
        for flags in ([], ["-O"]):
            out = subprocess.run([sys.executable, *flags, os.path.join(HERE, "pipeline_retries.py")],
                                 capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(json.loads(out.stdout), expected, flags)


class PlantedDefects(unittest.TestCase):
    def test_unsafe_aggregation_is_caught(self):
        row = pr.simulate("S4-deterministic-defect", "classified", "parallel", defect="any_job_success")
        self.assertTrue(row["false_success"])
        row = pr.simulate("S2-transient", "classified", "parallel", defect="unfinished_as_success")
        self.assertIn("publish started before every test finished", row["invariants"])

    def test_unsafe_retry_is_caught(self):
        row = pr.simulate("S3-flaky-defect", "classified", "parallel", defect="retry_assertion")
        self.assertTrue(row["false_success"])
        row = pr.simulate("S6-lost-ack", "classified-idempotent", "parallel", defect="ignore_idempotency_key")
        self.assertEqual(row["effects"], 2)

    def test_over_capacity_pool_is_caught(self):
        row = pr.simulate("S1-clean", "none", "serial", defect="pool_over")
        self.assertTrue(any("over capacity" in p for p in row["invariants"]))


class Guards(unittest.TestCase):
    """Checker paths the roster never reaches, found by mutation testing."""

    def test_invariants_flag_publish_without_passing_tests(self):
        attempts = {j: [dict(job=j, start=1, end=2)] for j in pr.TESTS}
        attempts["build"] = [dict(job="build", start=0, end=1)]
        attempts["publish"] = [dict(job="publish", start=2, end=3)]
        out = dict(route="parallel", outcome="delivered", effects=0, trace=[],
                   final_status={"test-a": "success", "test-b": "failed", "test-c": "success"})
        self.assertEqual(pr.invariants(out, attempts, 1), ["publish started without every test passing"])

    def test_invariants_flag_publish_when_a_test_never_ran(self):
        attempts = {j: [dict(job=j, start=1, end=2)] for j in pr.TESTS}
        attempts["build"] = [dict(job="build", start=0, end=1)]
        attempts["test-c"] = []
        attempts["publish"] = [dict(job="publish", start=2, end=3)]
        out = dict(route="parallel", outcome="delivered", effects=0, trace=[],
                   final_status={t: "success" for t in pr.TESTS})
        self.assertEqual(pr.invariants(out, attempts, 1), ["publish started before every test finished"])


if __name__ == "__main__":
    unittest.main()
