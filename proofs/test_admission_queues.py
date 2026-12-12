"""R07 regression suite. Expectations are the cells and event roster
pre-registered on issue 12, written here as literals, not computed."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import admission_queues as aq  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

# (policy, workload): expected fields, c = 1, K = 2, S = 10, D = 30
ORACLE = {
    ("unbounded", "Q1-sparse"): dict(useful=6, late=0, mean_wait=0, busy=60),
    ("bounded", "Q1-sparse"): dict(useful=6, late=0, mean_wait=0, busy=60, rejected=0),
    ("unbounded", "Q2-burst"): dict(useful=3, late=3, mean_wait=25, busy=60, peak_backlog=5,
                                    completions={"r0": 10, "r1": 20, "r2": 30, "r3": 40, "r4": 50, "r5": 60}),
    ("bounded", "Q2-burst"): dict(admitted=2, rejected=4, useful=2, mean_wait=5, busy=20),
    ("unbounded", "Q3-overload"): dict(useful=5, late=7, busy=120, last_completion=120, peak_backlog=6),
    ("bounded", "Q3-overload"): dict(admitted=7, rejected=5, useful=7, late=0, busy=70,
                                     rejected_ids=["r3", "r5", "r7", "r9", "r11"]),
    ("unbounded", "Q4-withdrawn"): dict(useful=2, late=1, withdrawn=2, cancelled=1, busy=35,
                                        completions={"r0": 10, "r2": 25, "r5": 35}),
    ("unbounded-no-cancel", "Q4-withdrawn"): dict(useful=2, late=1, wasted=3, busy=60),
    ("unbounded", "Q5-tenants"): dict(useful=3, completions={"A0": 10, "A1": 20, "A2": 30, "A3": 40, "A4": 50,
                                                             "A5": 60, "B0": 70, "B1": 80}),
    ("fair", "Q5-tenants"): dict(useful=3, completions={"A0": 10, "B0": 20, "A1": 30, "B1": 40, "A2": 50,
                                                        "A3": 60, "A4": 70, "A5": 80}),
}
FAIR_B_LATENCY = 29.0
FIFO_B_LATENCY = 74.0

ROSTER = [
    ["admit a", ["admitted", 1]],
    ["admit a", ["duplicate", 1]],
    ["admit b", ["admitted", 2]],
    ["admit c", ["rejected", None]],
    ["restart, admit c", ["rejected", None]],
    ["cancel a", "cancelled"],
    ["admit c", ["admitted", 4]],
    ["complete b", "completed"],
    ["admit b", ["duplicate", 2]],
    ["crash mid-admit d, restart", {"child_exit": 137, "recovered": "torn final record discarded", "active": ["c"]}],
    ["admit d", ["admitted", 6]],
    ["cancel b", "already-completed"],
    ["cancel z", "unknown"],
    ["reopen and read journal", {"reopened": True, "active": ["c", "d"], "one_admission_per_key": True,
                                 "journal": [[1, "admit", "a"], [2, "admit", "b"], [3, "cancel", "a"],
                                             [4, "admit", "c"], [5, "complete", "b"], [6, "admit", "d"]]}],
    ["corrupt middle record, reopen", "refused"],
]


def check(policy, workload, defect=None):
    got = aq.simulate(policy, workload, 1, defect=defect)
    return {k: got[k] for k in ORACLE[(policy, workload)]} == ORACLE[(policy, workload)], got


class Oracle(unittest.TestCase):
    def test_hand_derived_cells(self):
        for (policy, workload), expected in ORACLE.items():
            got = aq.simulate(policy, workload, 1)
            self.assertEqual({k: got[k] for k in expected}, expected, (policy, workload))
            self.assertEqual(got["obligations"], [], (policy, workload))

    def test_fairness_moves_delay_between_tenants(self):
        self.assertEqual(aq.simulate("fair", "Q5-tenants", 1)["tenant_mean_latency"]["B"], FAIR_B_LATENCY)
        self.assertEqual(aq.simulate("unbounded", "Q5-tenants", 1)["tenant_mean_latency"]["B"], FIFO_B_LATENCY)

    def test_tenant_with_no_completions_has_no_mean_latency(self):
        # Bounded admission rejects both of tenant B's requests; exclusion is not zero latency.
        for workers in (1, 2):
            got = aq.simulate("bounded", "Q5-tenants", workers)
            self.assertFalse(any(r == "B0" or r == "B1" for r in got["completions"]))
            self.assertIsNone(got["tenant_mean_latency"]["B"])
            self.assertEqual(got["tenant_mean_latency"]["A"], 15.0)


class Roster(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = aq.run_roster()

    def test_every_row_reconciles_and_keeps_its_obligations(self):
        for r in self.rows:
            self.assertEqual(r["obligations"], [], (r["policy"], r["workload"], r["workers"]))
            self.assertEqual(r["offered"], r["rejected"] + r["withdrawn"] + r["cancelled"]
                             + r["useful"] + r["late"] + r["wasted"])

    def test_only_the_bounded_policy_rejects(self):
        for r in self.rows:
            if r["policy"] != "bounded":
                self.assertEqual(r["rejected"], 0)
            else:
                self.assertLessEqual(r["peak_active"], 2 * r["workers"])


class Durable(unittest.TestCase):
    def test_registered_event_roster(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(aq.durable_roster(d), ROSTER)


class Cli(unittest.TestCase):
    def test_cli_matches_retained_output_in_both_modes(self):
        expected = json.load(open(os.path.join(HERE, "results", "admission-queues.json")))
        for flags in ([], ["-O"]):
            out = subprocess.run([sys.executable, *flags, os.path.join(HERE, "admission_queues.py")],
                                 capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(json.loads(out.stdout), expected, flags)


class PlantedDefects(unittest.TestCase):
    def test_queue_defects_are_caught(self):
        got = aq.simulate("bounded", "Q3-overload", 1, defect="bound_at_k")
        self.assertNotEqual(got["obligations"], [])
        self.assertFalse(check("unbounded", "Q4-withdrawn", "cancel_keeps_worker")[0])
        self.assertFalse(check("unbounded", "Q2-burst", "fifo_skips_head")[0])
        got = aq.simulate("unbounded", "Q4-withdrawn", 1, defect="drop_withdrawn_accounting")
        self.assertTrue(any("accounting" in p for p in got["obligations"]))

    def test_store_defects_are_caught(self):
        for defect in ("ignore_idempotency", "keep_torn_tail", "skip_corrupt"):
            with tempfile.TemporaryDirectory() as d:
                self.assertNotEqual(aq.durable_roster(d, defect=defect), ROSTER, defect)


class Guards(unittest.TestCase):
    """Paths the registered rosters never exercise, found by mutation testing."""

    def test_failed_checksum_on_a_complete_final_record_is_discarded(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "j.jsonl")
            s = aq.AdmissionStore(path, 2)
            s.admit("a")
            s.admit("b")
            lines = open(path).read().splitlines(True)
            lines[-1] = lines[-1].replace('"key":"b"', '"key":"x"')
            open(path, "w").write("".join(lines))
            s = aq.AdmissionStore(path, 2)
            self.assertEqual(s.recovered, "failed final record discarded")
            self.assertEqual(s.active(), ["a"])
            self.assertEqual(len(open(path).read().splitlines()), 1)

    def test_completing_an_unknown_key_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(aq.AdmissionStore(os.path.join(d, "j.jsonl"), 2).complete("z"), "not-active")

    def test_journal_check_sees_a_second_admission_of_one_key(self):
        with tempfile.TemporaryDirectory() as d:
            final = dict(aq.durable_roster(d, defect="ignore_idempotency"))["reopen and read journal"]
        self.assertFalse(final["one_admission_per_key"])

    def test_admission_count_ignores_other_operations_on_a_key(self):
        self.assertTrue(aq.one_admission_per_key([[1, "admit", "a"], [2, "cancel", "a"], [3, "complete", "a"]]))
        self.assertFalse(aq.one_admission_per_key([[1, "admit", "a"], [2, "cancel", "a"], [3, "admit", "a"]]))

    def test_obligation_checker_flags_double_service_and_overlap(self):
        r = aq.Request("r0", "A", 0)
        r.state, r.starts = "useful", 2
        out = dict(policy="unbounded", offered=1, rejected=0, withdrawn=0, cancelled=0, useful=1, late=0,
                   wasted=0, peak_active=1)
        problems = aq.obligations(out, [r], [(0, 0, 10, "r0"), (1, 0, 10, "x"), (0, 5, 15, "r0")], 2)
        self.assertEqual(problems, ["r0 served 2 times", "worker 0 overlapped at 5"])


if __name__ == "__main__":
    unittest.main()
