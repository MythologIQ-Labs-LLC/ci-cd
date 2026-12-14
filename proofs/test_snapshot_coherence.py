"""Regression tests for the R06 multi-file snapshot coherence experiment.

REGISTERED is copied from the pre-registration on issue #11 and must not be
edited to match a run. Each cell is "hold" or "accept" plus the flags the
accepted input carries: m = mixed generation, a = misattributed subject,
s = stale at admission.
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

import snapshot_coherence as sc

HERE = Path(__file__).resolve().parent
EXPECTED = HERE / "results" / "snapshot-coherence.json"

REGISTERED = {
    "S1-stable": ("accept", "accept", "accept", "accept"),
    "S2-update-between-reads": ("accept mas", "hold", "hold", "hold"),
    "S3-writer-stopped-midway": ("accept ma", "accept m", "hold", "hold"),
    "S4-aba-right": ("accept mas", "accept mas", "hold", "hold"),
    "S5-right-missing": ("hold", "hold", "hold", "hold"),
    "S6-update-after-decision": ("accept s", "accept s", "accept s", "accept s"),
    "S7-identical-rewrite": ("accept", "accept", "accept", "hold"),
    "S8-update-before-capture": ("accept", "accept", "accept", "accept"),
    "S9-incorrect-manifest": ("accept", "accept", "hold", "accept"),
}
# accepted / mixed / misattributed / stale / holds of valid coherent input
REGISTERED_TOTALS = {
    "M1-sequential": (8, 3, 3, 3, 0),
    "M2-pre-post": (7, 2, 1, 2, 0),
    "M3-manifest": (4, 0, 0, 1, 1),
    "M4-conservative": (4, 0, 0, 1, 1),
}


def cell(row):
    if row["decision"] == "hold":
        return "hold"
    flags = "".join(f for f, key in (("m", "mixed"), ("a", "misattributed"), ("s", "stale")) if row[key])
    return f"accept {flags}".strip()


def table(report):
    return {s: tuple(cell(report["results"][s][m]) for m in sc.MECHANISMS) for s in report["results"]}


def totals(report):
    return {m: (v["accepted"], v["mixed"], v["misattributed"], v["stale"], v["coherent_input_held"])
            for m, v in report["summary"].items()}


class Registered(unittest.TestCase):
    def setUp(self):
        self.report = sc.run(sc.SCHEDULES)

    def test_matches_preregistered_table(self):
        self.assertEqual(table(self.report), REGISTERED)

    def test_matches_preregistered_totals(self):
        self.assertEqual(totals(self.report), REGISTERED_TOTALS)

    def test_oracle_flags_every_mixed_acceptance(self):
        for schedule, rows in self.report["results"].items():
            for mechanism, row in rows.items():
                if row["decision"] == "accept":
                    self.assertEqual(row["oracle_ok"], not row["mixed"], (schedule, mechanism))

    def test_holds_are_fail_closed_on_missing_input(self):
        reasons = {row["reason"] for row in self.report["results"]["S5-right-missing"].values()}
        self.assertEqual(reasons, {"missing"})

    def test_cli_matches_retained_output_in_both_modes(self):
        expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
        for flags in ([], ["-O"]):
            out = subprocess.run([sys.executable, *flags, str(HERE / "snapshot_coherence.py"), "--exploratory"],
                                 capture_output=True, text=True, check=True).stdout
            self.assertEqual(json.loads(out), expected, flags)


class Parsing(unittest.TestCase):
    def test_unlabelled_content_holds_under_every_mechanism(self):
        corrupt = {"after_P0": [lambda s: s.put("left.txt", b"alpha")]}
        for mechanism in sc.MECHANISMS:
            self.assertEqual(sc.trial(mechanism, corrupt)["decision"], "hold", mechanism)
        for bad in (b"alpha", b"x=1;alpha", b"g=1alpha"):
            with self.assertRaises(sc.Hold):
                sc.label(bad)

    def test_every_malformed_label_holds_in_either_file(self):
        # Malformed or incomplete generation fails closed: any label that is not g=<digits>,
        # in the left or the right file, is a hold, never an exception or an acceptance.
        for bad in (b"g=x;alpha", b"g=;alpha", b"g=-1;alpha", b"g=\xd9\xa1;alpha", b"\xff;alpha", b"alpha"):
            with self.subTest(label=bad):
                with self.assertRaises(sc.Hold):
                    sc.label(bad)
            for name in ("left.txt", "right.txt"):
                corrupt = {"after_P0": [lambda s, n=name, b=bad: s.put(n, b)]}
                for mechanism in sc.MECHANISMS:
                    with self.subTest(label=bad, file=name, mechanism=mechanism):
                        self.assertEqual(sc.trial(mechanism, corrupt)["decision"], "hold")


class Exploratory(unittest.TestCase):
    """Added after the registered run; not part of the registered claim."""

    def test_relabelled_tamper_reaches_output_under_sequential_and_pre_post(self):
        report = sc.run(sc.EXPLORATORY)
        rows = report["results"]["X1-relabelled-tamper"]
        for mechanism in ("M1-sequential", "M2-pre-post"):
            self.assertEqual(rows[mechanism]["decision"], "accept")
            self.assertFalse(rows[mechanism]["mixed"])
            self.assertFalse(rows[mechanism]["oracle_ok"])
        self.assertEqual(rows["M3-manifest"]["decision"], "hold")


def m2_compares_p0_with_itself(store, hook):
    hook("before_P0")
    store.window_open = True
    before = {name: store.get(name) for name in sc.FILES}
    hook("after_P0")
    left = store.get("left.txt")
    hook("after_R1")
    right = store.get("right.txt")
    hook("after_R2")
    store.window_open = False
    if None in before.values() or left is None or right is None:
        raise sc.Hold("missing")
    hook("after_P3")
    return left, right, (sc.label(before["left.txt"]), sc.label(before["right.txt"]))


def m4_ignores_journal(store, hook):
    original = store.window_writes
    store.window_writes = lambda: 0
    try:
        return sc.mechanism_m4(store, hook)
    finally:
        store.window_writes = original


DEFECTS = {
    "m3_without_digest_check": ("M3-manifest", lambda s, h: sc.mechanism_m3(s, h, check_digests=False), None),
    "m2_compares_p0_with_itself": ("M2-pre-post", m2_compares_p0_with_itself, None),
    "m4_ignores_write_journal": ("M4-conservative", m4_ignores_journal, None),
    "oracle_accepts_any_output": ("M1-sequential", None, "any"),
}


class AnyOutput(dict):
    def values(self):
        return _Everything()

    def get(self, key, default=None):
        return _Everything()


class _Everything:
    def __contains__(self, item):
        return True

    def __eq__(self, other):
        return True


def detected(name, schedules):
    mechanism, runner, oracle = DEFECTS[name]
    for schedule_name, schedule in schedules.items():
        honest = sc.trial(mechanism, schedule)
        planted = sc.trial(mechanism, schedule, runner=runner, oracle=AnyOutput() if oracle else None)
        if oracle:
            if planted["decision"] == "accept" and planted["oracle_ok"] != honest["oracle_ok"]:
                return schedule_name
        elif cell(planted) != cell(honest) or planted.get("oracle_ok") != honest.get("oracle_ok"):
            return schedule_name
    return None


class PlantedDefects(unittest.TestCase):
    def test_registered_schedules_detect_these_defects(self):
        for name in ("m2_compares_p0_with_itself", "m4_ignores_write_journal", "oracle_accepts_any_output"):
            self.assertIsNotNone(detected(name, sc.SCHEDULES), name)

    def test_digest_check_is_redundant_on_registered_schedules(self):
        # Observed negative result: the registered schedules never change a
        # file's bytes without changing its generation label, so removing the
        # digest check goes undetected. Kept as a recorded limitation.
        self.assertIsNone(detected("m3_without_digest_check", sc.SCHEDULES))

    def test_exploratory_schedule_detects_missing_digest_check(self):
        self.assertEqual(detected("m3_without_digest_check", sc.EXPLORATORY), "X1-relabelled-tamper")


if __name__ == "__main__":
    unittest.main()
