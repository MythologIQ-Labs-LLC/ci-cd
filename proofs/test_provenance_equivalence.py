"""Regression tests for R09 (artifact identity, provenance and target semantics).

The expected dispositions are written out here by hand from the pre-registration
on issue 14 and are not imported from the module. Cases whose toolchain or
interpreter is absent are NOT_RUN and are not compared.
"""
import io
import json
import os
import platform
import subprocess
import sys
import unittest
from unittest import mock

import provenance_equivalence as pe

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "provenance_equivalence.py")

EXPECTED = {
    ("C1-gcc", "linux-x86_64"): ("promote", None),
    ("C2-clang", "linux-x86_64"): ("promote", None),
    ("C3-gcc-rebuild", "linux-x86_64"): ("reproduced", None),
    ("C4-zipapp", "python3.11"): ("promote", None),
    ("C4-zipapp", "python3.12"): ("promote", None),
    ("C4-zipapp", "python3.13"): ("promote", None),
    ("C5-batched", "python3.11"): ("reject", "semantics"),
    ("C5-batched", "python3.12"): ("promote", None),
    ("C5-batched", "python3.13"): ("promote", None),
    ("C6-absent-resource", "linux-x86_64"): ("reject", "semantics"),
    ("C7-truncated", "python3.13"): ("reject", "identity"),
    ("C8-mislabelled", "linux-x86_64"): ("reject", "provenance"),
    ("C9-untrusted-builder", "linux-x86_64"): ("reject", "provenance"),
    ("C10-defective-source", "linux-x86_64"): ("reject", "semantics"),
    ("C11-interface-mismatch", "python3.13"): ("reject", "semantics"),
}


def run_once(defect=None):
    rows, evidence = pe.run_cases(defect)
    return {(r["case"], r["target"]): r for r in rows}, evidence


class Registration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.evidence = run_once()

    def executed(self):
        return {k: r for k, r in self.rows.items() if r["disposition"] != "NOT_RUN"}

    def test_module_registration_equals_the_hand_copy(self):
        self.assertEqual(pe.REGISTERED, EXPECTED)

    def test_every_executed_case_matches_its_registered_disposition(self):
        executed = self.executed()
        if not executed:
            self.skipTest("NOT_RUN: no toolchain or interpreter present")
        for key, row in executed.items():
            if key in EXPECTED:
                self.assertEqual((row["disposition"], row["rejected_at"]), EXPECTED[key], key)

    def test_every_registered_case_appears_once(self):
        listed = [k for k in self.rows if k in EXPECTED]
        self.assertEqual(sorted(listed), sorted(EXPECTED))

    def test_unavailable_platforms_are_not_run(self):
        for platform_name in ("windows-x86_64", "macos-arm64", "linux-arm64"):
            self.assertEqual(self.rows[("all", platform_name)]["disposition"], "NOT_RUN")

    def test_semantics_outputs_and_reasons(self):
        r = self.rows[("C10-defective-source", "linux-x86_64")]
        if r["disposition"] == "NOT_RUN":
            self.skipTest("NOT_RUN: native toolchain absent")
        self.assertTrue(r["identity"] and r["provenance"])
        self.assertEqual(r["semantics_note"], "output 'count=8 sum=31 max=3'")
        c3 = self.rows[("C3-gcc-rebuild", "linux-x86_64")]
        if self.rows[("C2-clang", "linux-x86_64")]["disposition"] == "NOT_RUN":
            # Clang absent: the GCC-only cases above still ran; there is nothing to compare.
            self.assertIsNone(c3["differs_from_clang"])
        else:
            self.assertTrue(c3["differs_from_clang"], "gcc and clang bytes were expected to differ (C2)")

    def test_c11_names_the_interface(self):
        r = self.rows[("C11-interface-mismatch", "python3.13")]
        if r["disposition"] == "NOT_RUN":
            self.skipTest("NOT_RUN: python3.13 absent")
        self.assertEqual(r["semantics_note"], "interface 1, consumer requires 2")



class SingleCompilerEnvironment(unittest.TestCase):
    """The registration tests pass on a supported machine that has only one compiler."""

    def test_registration_passes_with_only_one_compiler(self):
        if not (platform.system() == "Linux" and platform.machine() in ("x86_64", "AMD64")):
            self.skipTest("NOT_RUN: native platform absent")
        real = pe.shutil.which
        for missing in ("clang", "gcc"):
            if real({"clang": "gcc", "gcc": "clang"}[missing]) is None:
                continue
            with self.subTest(missing=missing), \
                    mock.patch.object(pe.shutil, "which", lambda c, m=missing: None if c == m else real(c)):
                suite = unittest.defaultTestLoader.loadTestsFromTestCase(Registration)
                result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
                self.assertTrue(result.wasSuccessful(),
                                [str(t) + "\n" + tb for t, tb in result.failures + result.errors])

class InterpreterSelection(unittest.TestCase):
    """A launcher that needs its selection variable still starts the selected Python."""

    def test_shim_that_reads_its_selection_variable_still_runs(self):
        import tempfile
        # Wrap an interpreter that starts Python here; a launcher on PATH that cannot is skipped.
        usable = [(i, pe.resolve_interpreter(i)) for i in pe.INTERPRETERS if pe.shutil.which(i)]
        target, real = next(((i, r) for i, r in usable if r), (None, None))
        if target is None:
            self.skipTest("NOT_RUN: no target interpreter that starts Python here")
        with tempfile.TemporaryDirectory() as shims, tempfile.TemporaryDirectory() as work:
            shim = os.path.join(shims, target)
            with open(shim, "w") as f:
                f.write("#!/bin/sh\n[ -n \"$R09_SHIM_SELECT\" ] || exit 127\n"
                        f"exec {real} \"$@\"\n")
            os.chmod(shim, 0o755)
            env = {"PATH": shims + os.pathsep + os.environ.get("PATH", ""), "R09_SHIM_SELECT": "1"}
            with mock.patch.dict(os.environ, env):
                self.assertEqual(pe.shutil.which(target), shim)
                lab = pe.Lab(work)
                data, _ = lab.build_zipapp(pe.PLAIN_APP)
                ok, why = lab.check_semantics(data, "zipapp", target, pe.ORACLE)
        self.assertTrue(ok, why)

    def test_launcher_that_cannot_start_python_here_is_not_run(self):
        import tempfile
        with tempfile.TemporaryDirectory() as shims:
            for interp in pe.INTERPRETERS:
                shim = os.path.join(shims, interp)
                with open(shim, "w") as f:
                    f.write("#!/bin/sh\necho 'version not installed' >&2\nexit 127\n")
                os.chmod(shim, 0o755)
            with mock.patch.dict(os.environ, {"PATH": shims + os.pathsep + os.environ.get("PATH", "")}):
                self.assertIsNone(pe.resolve_interpreter(pe.INTERPRETERS[0]))
                rows, _ = pe.run_cases()
        for r in rows:
            if r["target"] in pe.INTERPRETERS:
                self.assertEqual(r["disposition"], "NOT_RUN", r)
                self.assertIn("does not start", r["reason"], r)
        self.assertEqual(pe.deviations(rows), [])


class PlantedDefects(unittest.TestCase):
    def deviations(self, defect):
        rows, _ = pe.run_cases(defect)
        return pe.deviations(rows)

    def assert_caught(self, defect, case):
        found = self.deviations(defect)
        if not any(case in f for f in found) and all(
                r["disposition"] == "NOT_RUN" for r in pe.run_cases()[0] if r["case"].startswith(case)):
            self.skipTest(f"NOT_RUN: {case} not executable here")
        self.assertTrue(any(case in f for f in found), (defect, found))

    def test_skipping_semantics_fails_c10(self):
        self.assert_caught("skip_semantics", "C10-defective-source")

    def test_trusting_the_label_fails_c8(self):
        self.assert_caught("trust_label", "C8-mislabelled")

    def test_ignoring_the_interface_fails_c11(self):
        self.assert_caught("ignore_interface", "C11-interface-mismatch")

    def test_not_run_as_promote_is_caught(self):
        found = self.deviations("not_run_as_promote")
        self.assertIn("windows-x86_64: unexecuted platform reported as promote", found)

    def test_c7_is_still_rejected_at_semantics_with_identity_off(self):
        rows, _ = pe.run_cases("identity_off")
        r = {(x["case"], x["target"]): x for x in rows}[("C7-truncated", "python3.13")]
        if r["disposition"] == "NOT_RUN":
            self.skipTest("NOT_RUN: python3.13 absent")
        self.assertEqual((r["disposition"], r["rejected_at"]), ("reject", "semantics"))
        self.assertEqual(r["semantics_note"], "invalid archive: BadZipFile")


class Guards(unittest.TestCase):
    def test_absent_interpreter_is_not_run_not_promote(self):
        real = pe.shutil.which
        with mock.patch.object(pe.shutil, "which", lambda c: None if c == "python3.11" else real(c)):
            rows, _ = pe.run_cases()
        r = {(x["case"], x["target"]): x for x in rows}
        self.assertEqual(r[("C4-zipapp", "python3.11")]["disposition"], "NOT_RUN")
        self.assertEqual(r[("C5-batched", "python3.11")]["disposition"], "NOT_RUN")
        self.assertEqual(pe.deviations(rows), [])

    def test_native_cases_follow_their_own_compiler(self):
        # With only one compiler present, the cases that need only that compiler still run;
        # only the cases that need both are NOT_RUN.
        if not (platform.system() == "Linux" and platform.machine() in ("x86_64", "AMD64")):
            self.skipTest("NOT_RUN: native platform absent")
        real = pe.shutil.which
        gcc_only = {"C1-gcc", "C3-gcc-rebuild", "C6-absent-resource", "C9-untrusted-builder", "C10-defective-source"}
        for missing, runs in (("clang", gcc_only), ("gcc", {"C2-clang"})):
            if real({"clang": "gcc", "gcc": "clang"}[missing]) is None:
                continue
            with self.subTest(missing=missing), \
                    mock.patch.object(pe.shutil, "which", lambda c, m=missing: None if c == m else real(c)):
                rows = {r["case"]: r for r in pe.run_cases()[0] if r["target"] == "linux-x86_64"}
            for case, row in rows.items():
                with self.subTest(missing=missing, case=case):
                    self.assertEqual(row["disposition"] != "NOT_RUN", case in runs, row)
            self.assertEqual(pe.deviations(list(rows.values())), [])

    def test_deviations_reports_a_wrong_rejecting_check(self):
        row = dict(case="C8-mislabelled", target="linux-x86_64", disposition="reject", rejected_at="semantics")
        self.assertEqual(len(pe.deviations([row])), 1)

    def test_deviations_ignores_not_run_rows(self):
        row = dict(case="C1-gcc", target="linux-x86_64", disposition="NOT_RUN", rejected_at=None)
        self.assertEqual(pe.deviations([row]), [])

    def test_gate_stops_at_the_first_failing_check(self):
        data, statement = b"x", dict(subject=dict(sha256="0"), builder="unknown-runner")
        with mock.patch.object(pe.Lab, "check_semantics", lambda *a, **k: (False, "stub")):
            lab = pe.Lab("/nonexistent")
            row = lab.gate("C", "t", data, statement, "zipapp", pe.ORACLE)
        self.assertEqual((row["identity"], row["provenance"], row["semantics"]), (False, False, False))
        self.assertEqual(row["rejected_at"], "identity")

    def test_cli_exits_non_zero_on_a_deviation(self):
        bad = [dict(case="C1-gcc", target="linux-x86_64", disposition="reject", rejected_at="semantics")]
        with mock.patch.object(pe, "run_cases", lambda: (bad, {})), \
                mock.patch("sys.stdout", new_callable=lambda: open(os.devnull, "w")):
            self.assertEqual(pe.main([]), 1)


class Cli(unittest.TestCase):
    def test_output_is_identical_in_normal_and_optimized_mode(self):
        outs = []
        for flags in ([], ["-O"]):
            p = subprocess.run([sys.executable, *flags, SCRIPT], capture_output=True, text=True, timeout=300)
            self.assertEqual(p.returncode, 0, p.stdout[-2000:] + p.stderr[-2000:])
            outs.append(json.loads(p.stdout))
        self.assertEqual(outs[0], outs[1])
        self.assertEqual(outs[0]["deviations"], [])

    def test_evidence_mode_reports_tools_and_rows(self):
        p = subprocess.run([sys.executable, SCRIPT, "--evidence"], capture_output=True, text=True, timeout=300)
        self.assertEqual(p.returncode, 0)
        report = json.loads(p.stdout)
        self.assertIn("tools", report["evidence"])
        self.assertEqual(len(report["rows"]), len(pe.run_cases()[0]))


if __name__ == "__main__":
    unittest.main()
