"""Regression tests for the bounded-fuzzing demonstration (Chapter 1).

EXPECTED was written before the implementation was first run and is compared
with the run, not edited to match it.
"""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import bounded_fuzzing as bf

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "bounded_fuzzing.py"
RETAINED = HERE / "results" / "bounded-fuzzing.json"
BOTH_MODES = ([], ["-O"])

# target: (planted faults found, reasons it is refused)
EXPECTED = {
    "good": ({"short-header", "short-value"}, []),
    "crash-only": ({"short-header"}, ["planted fault not found: short-value"]),
    "swallows-errors": (set(), ["planted fault not found: short-header", "planted fault not found: short-value"]),
    "misframed": ({"short-header"}, ["no input was accepted", "planted fault not found: short-value"]),
}


def cli(flags, *args):
    return subprocess.run([sys.executable, *flags, str(SCRIPT), *args], capture_output=True, text=True, timeout=120)


def main(*args):
    """Run the command in this process, so a test can patch the parser it uses."""
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = bf.main(list(args))
    return code, out.getvalue()


def refuses_with_wrong_error(data):
    """The current parser with a new fault: an undocumented error instead of a refusal."""
    if data[:4] != bf.MAGIC:
        raise ValueError("undocumented")
    return bf.make_parser()(data)


class Qualification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = bf.run()

    def test_targets_match_expectation(self):
        observed = {name: ({fault for fault, hit in row["planted_faults"].items() if hit["found"]}, row["reasons"])
                    for name, row in self.report["targets"].items()}
        self.assertEqual(observed, EXPECTED)

    def test_only_the_good_target_qualifies(self):
        verdicts = {name: row["qualified"] for name, row in self.report["targets"].items()}
        self.assertEqual(verdicts, {name: not reasons for name, (_, reasons) in EXPECTED.items()})

    def test_accepted_input_is_a_separate_condition(self):
        # With only the early fault planted, the misframed target finds it although the parser
        # never accepted one of its inputs. Nothing but the accepted-input condition refuses it.
        early = {"short-header": bf.PLANTED["short-header"]}
        self.assertEqual(bf.qualify(bf.TARGETS["misframed"], early)["reasons"], ["no input was accepted"])

    def test_exit_status_in_both_modes(self):
        for flags in BOTH_MODES:
            for name, (_, reasons) in EXPECTED.items():
                with self.subTest(target=name, flags=flags):
                    self.assertEqual(cli(flags, "qualify", name).returncode, 1 if reasons else 0)

    def test_retained_output_in_both_modes(self):
        retained = json.loads(RETAINED.read_text(encoding="utf-8"))
        for flags in BOTH_MODES:
            run = cli(flags)
            self.assertEqual((run.returncode, json.loads(run.stdout)), (0, retained), flags)

    def test_a_finding_on_the_current_parser_refuses_the_target(self):
        row = bf.qualify(bf.TARGETS["good"], current=bf.PLANTED["short-value"])
        self.assertIn("finding on the current parser", row["reasons"])

    def test_default_command_fails_if_a_verdict_changes(self):
        for changed in (dict(bf.TARGETS, good=bf.crash_only), {"good": bf.good, "crash-only": bf.good}):
            with mock.patch.object(bf, "TARGETS", changed):
                self.assertEqual(main()[0], 1)

    def test_reports_never_contain_an_input(self):
        planted = {"any": refuses_with_wrong_error}
        for target in bf.TARGETS.values():
            for name, row in bf.qualify(target, planted, current=refuses_with_wrong_error)["planted_faults"].items():
                self.assertEqual(set(row), {"found", "executed", "kind"}, name)

    def test_no_execution_does_not_qualify(self):
        self.assertFalse(bf.qualify(bf.TARGETS["good"], runs=0)["qualified"])


class Replay(unittest.TestCase):
    def test_saved_samples_pass_on_the_current_parser(self):
        self.assertEqual(bf.replay(), [])
        for flags in BOTH_MODES:
            self.assertEqual(cli(flags, "replay").returncode, 0, flags)

    def test_each_kept_input_fails_on_the_fault_it_came_from(self):
        for fault, parser in bf.PLANTED.items():
            self.assertIn(f"found-{fault}", " ".join(bf.replay(parser=parser)), fault)

    def test_kept_inputs_are_the_ones_the_search_found(self):
        kept = {name: data for name, data, _ in bf.SAMPLES if name.startswith("found-")}
        self.assertEqual(set(kept), {f"found-{fault}" for fault in bf.PLANTED})
        for fault, parser in bf.PLANTED.items():
            hit = bf.search(bf.TARGETS["good"], parser, bf.RUNS)["finding"]
            self.assertTrue(hit["input"] == kept[f"found-{fault}"], fault)  # no bytes in the failure message

    def test_replay_command_fails_on_a_faulty_parser(self):
        for fault, parser in bf.PLANTED.items():
            with mock.patch.object(bf, "parse", parser):
                self.assertEqual(main("replay")[0], 1, fault)

    def test_a_refused_valid_sample_fails_the_replay(self):
        self.assertTrue(any("valid" in p for p in bf.replay(target=bf.TARGETS["misframed"])))

    def test_a_parser_that_accepts_an_invalid_sample_fails_the_replay(self):
        self.assertTrue(bf.replay(target=lambda parse, data: True))


class Search(unittest.TestCase):
    def test_time_limit_stops_a_clean_search(self):
        start = time.monotonic()
        result = bf.search(bf.TARGETS["good"], bf.parse, seconds=0.5)
        self.assertLess(time.monotonic() - start, 3)
        self.assertGreaterEqual(result["seconds"], 0.5)
        self.assertTrue(result["finding"] is None)
        self.assertGreater(result["accepted_new"], 0)

    def test_command_uses_the_sound_target_a_fresh_seed_and_the_given_limit(self):
        with mock.patch.object(bf, "search", return_value=bf.search(bf.good, bf.parse, runs=10)) as called:
            self.assertEqual(main("search", "--seconds", "7", "--save", "unused")[0], 0)
        called.assert_called_once_with(bf.good, bf.parse, seconds=7.0, seed=None)

    def test_limit_must_be_positive_and_finite(self):
        for value in ("0", "-1", "inf", "nan"):
            self.assertEqual(cli([], "search", f"--seconds={value}", "--save", "unused").returncode, 2, value)

    def test_command_fails_on_a_finding_and_logs_only_its_kind_and_size(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(bf, "parse", bf.PLANTED["short-value"]):
            code, out = main("search", "--seconds", "30", "--save", tmp)
            size = len(next(Path(tmp).iterdir()).read_bytes())
        self.assertEqual(code, 1)
        self.assertRegex(out, r"\Aran \d+ s, executed \d+, accepted \d+, of which \d+ distinct new inputs\n"
                              rf"finding: WrongAnswer, {size} bytes, saved in \S+\n\Z")

    def test_clean_search_exits_zero_in_both_modes(self):
        for flags in BOTH_MODES:
            with tempfile.TemporaryDirectory() as tmp:
                run = cli(flags, "search", "--seconds", "0.5", "--save", tmp)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_finding_is_saved(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = bf.search(bf.TARGETS["good"], bf.PLANTED["short-value"], runs=bf.RUNS)
            bf.report_search(result, Path(tmp) / "new")
            saved = [p.read_bytes() for p in (Path(tmp) / "new").iterdir()]
            self.assertTrue(saved == [result["finding"]["input"]])  # no bytes in the failure message

    def test_search_that_accepts_nothing_fails(self):
        result = bf.search(bf.TARGETS["misframed"], bf.parse, runs=bf.RUNS)
        self.assertTrue(result["finding"] is None)
        self.assertEqual(bf.search_exit(result), 1)

    def test_a_parser_that_exits_is_a_finding(self):
        def leaves(data):
            raise SystemExit(0)
        self.assertEqual(bf.search(bf.TARGETS["good"], leaves, runs=5)["finding"]["kind"], "SystemExit")
        self.assertEqual(len(bf.replay(parser=leaves)), len(bf.SAMPLES))

    def test_search_that_finds_something_fails(self):
        self.assertEqual(bf.search_exit(bf.search(bf.TARGETS["good"], bf.PLANTED["short-header"], runs=bf.RUNS)), 1)


class Template(unittest.TestCase):
    def test_search_runs_only_on_a_schedule_or_by_hand(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("NOT_RUN: PyYAML unavailable")
        doc = yaml.safe_load((HERE.parent / "workflows" / "39-bounded-fuzzing.yml").read_text(encoding="utf-8"))
        conditions = [step.get("if") for step in doc["jobs"]["fuzz"]["steps"] if " search " in step.get("run", "")]
        self.assertEqual(conditions, ["${{ github.event_name == 'schedule' || github.event_name == 'workflow_dispatch' }}"])

    def test_local_check_does_not_claim_the_search_ran(self):
        run = subprocess.run([sys.executable, str(HERE / "check_workflows.py"),
                              str(HERE.parent / "workflows" / "39-bounded-fuzzing.yml")],
                             cwd=HERE.parent, capture_output=True, text=True, timeout=120)
        if run.returncode == 2:
            self.skipTest("NOT_RUN: PyYAML unavailable")
        self.assertEqual(run.returncode, 0, run.stdout)
        self.assertEqual(json.loads(run.stdout)["reports"][0]["notes"]["fixture_runs"],
                         ["proofs/bounded_fuzzing.py -> 0", "proofs/bounded_fuzzing.py replay -> 0"])


class Parser(unittest.TestCase):
    def test_round_trip_and_refusals(self):
        self.assertEqual(bf.parse(bf.encode({"name": "demo", "note": "é"})), {"name": "demo", "note": "é"})
        for data in (b"", b"REL1", b"REL2\x00", b"REL1\x01", b"REL1\x00x", b"REL1\x01\x01A\x00\x00",
                     b"REL1\x01\x01a\x00\x01\xff", b"REL1\x02\x01a\x00\x00\x01a\x00\x00"):
            with self.subTest(data=data), self.assertRaises(bf.Rejected):
                bf.parse(data)


if __name__ == "__main__":
    unittest.main()
