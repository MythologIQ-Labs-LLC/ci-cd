"""Planted-defect checks for proofs/check_workflows.py in normal and optimized modes."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / "workflows" / "03-required-fanin.yml"
GATE = 'run: test "$ASSURANCE" = success && test "$DEPENDENCIES" = success'

try:
    import yaml  # noqa: F401
    HAVE_YAML = True
except ImportError:
    HAVE_YAML = False

# name: (old text, new text, expected problem substring)
DEFECTS = {
    "malformed_yaml": ("jobs:\n", "jobs:\n  - [unclosed\n", "YAML parse error"),
    "missing_header": ("# Reference template; inactive until copied into .github/workflows/.\n", "", "header"),
    "unpinned_action": ("actions/checkout@11d5960a326750d5838078e36cf38b85af677262", "actions/checkout@v4", "unpinned action"),
    "write_permission": ("  contents: read\n", "  contents: write\n", "top-level permissions"),
    "job_permission": ("  gate:\n", "  gate:\n    permissions:\n      contents: write\n", "elevates permissions"),
    "privileged_trigger": ("  workflow_dispatch: {}\n", "  pull_request_target: {}\n", "privileged trigger"),
    "secret_reference": ("ASSURANCE: ${{ needs.assurance.result }}", "ASSURANCE: ${{ secrets.TOKEN }}", "secret reference"),
    "unknown_need": ("needs: [assurance, dependencies]", "needs: [assurance, dependencies, absent]", "unknown job"),
    "run_interpolation": (GATE, 'run: test "${{ needs.assurance.result }}" = success', "interpolated directly"),
    "gate_admits_failure": (GATE, 'run: test "$ASSURANCE" != cancelled', "gate admits"),
    "gate_ignores_need": (GATE, 'run: test "$ASSURANCE" = success', "gate admits dependencies='failure'"),
    "gate_env_missing": ("          DEPENDENCIES: ${{ needs.dependencies.result }}\n", "", "does not inspect"),
    "unknown_pattern": ("proofs/patterns.py assurance", "proofs/patterns.py assurence", "unknown pattern"),
    "persisted_credentials": ("persist-credentials: false", "persist-credentials: true", "persists credentials"),
    "missing_timeout": ("    timeout-minutes: 5\n    steps:\n      - name: Require", "    steps:\n      - name: Require", "timeout-minutes"),
    "shell_syntax": (GATE, 'run: test "$ASSURANCE" = success && (', "shell syntax"),
    "gate_later_step_fails": (GATE + "\n", GATE + "\n      - run: exit 1\n", "gate admits no combination"),
    "gate_tolerates_failure": ("      - name: Require all obligations\n", "      - name: Require all obligations\n        continue-on-error: true\n",
                               "gate admits assurance='failure'"),
    "gate_job_tolerates_failure": ("    if: ${{ always() }}\n", "    if: ${{ always() }}\n    continue-on-error: true\n",
                                   "gate job sets continue-on-error"),
    "gate_step_condition": ("      - name: Require all obligations\n", "      - name: Require all obligations\n        if: ${{ false }}\n",
                            "has an if condition"),
    "status_condition": ("    if: ${{ always() }}\n", "    if: success() || failure()\n", "status function other than always()"),
    "fixture_step_condition": ("      - run: python proofs/patterns.py assurance\n",
                               "      - if: ${{ false }}\n        run: python proofs/patterns.py assurance\n",
                               "fixture step"),
    "argument_prefix": ("proofs/patterns.py assurance", "proofs/patterns.py assurance2", "unknown pattern 'assurance2'"),
    "unsupported_arguments": ("proofs/patterns.py assurance", "proofs/patterns.py assurance 'two words'",
                              "unsupported fixture command syntax"),
}


def check(flags, path):
    run = subprocess.run([sys.executable, *flags, str(HERE / "check_workflows.py"), "--no-execute", str(path)],
                         cwd=ROOT, capture_output=True, text=True, timeout=120)
    return run.returncode, json.loads(run.stdout)


@unittest.skipUnless(HAVE_YAML, "NOT_RUN: PyYAML unavailable")
class WorkflowChecks(unittest.TestCase):
    def test_catalog_passes_in_both_modes(self):
        outputs = []
        for flags in ([], ["-O"]):
            with self.subTest(flags=flags):
                run = subprocess.run([sys.executable, *flags, str(HERE / "check_workflows.py")],
                                     cwd=ROOT, capture_output=True, text=True, timeout=600)
                self.assertEqual(run.returncode, 0, run.stdout[-2000:])
                report = json.loads(run.stdout)
                self.assertEqual(report["templates"], 33)
                self.assertFalse(report["active_workflow_directory"])
                outputs.append(report)
        self.assertEqual(outputs[0], outputs[1])

    def test_planted_defects_fail_in_both_modes(self):
        source = BASE.read_text(encoding="utf-8")
        for name, (old, new, expected) in DEFECTS.items():
            self.assertGreaterEqual(source.count(old), 1, name)
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / BASE.name
                path.write_text(source.replace(old, new, 1), encoding="utf-8")
                for flags in ([], ["-O"]):
                    with self.subTest(defect=name, flags=flags):
                        code, report = check(flags, path)
                        self.assertEqual(code, 1)
                        problems = " | ".join(report["reports"][0]["problems"])
                        self.assertIn(expected, problems)

    def test_template_in_active_directory_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            active = Path(tmp) / ".github" / "workflows"
            active.mkdir(parents=True)
            path = active / BASE.name
            path.write_text(BASE.read_text(encoding="utf-8"), encoding="utf-8")
            for flags in ([], ["-O"]):
                with self.subTest(flags=flags):
                    code, report = check(flags, path)
                    self.assertEqual(code, 1)
                    self.assertIn("active .github/workflows", " ".join(report["reports"][0]["problems"]))

    def test_output_transport_is_resolved_not_bypassed(self):
        # Template 18 hands each fixture's report to `compare` through a step output and a job
        # output. Breaking either link must fail the check rather than reuse the fixture's stdout.
        shadow = ROOT / "workflows" / "18-shadow-migration.yml"
        source = shadow.read_text(encoding="utf-8")
        breaks = {
            "empty_job_outputs": ("report: ${{ steps.observe.outputs.report }}", 'report: ""',
                                  "fixture command failed: proofs/shadow_compare.py compare"),
            "renamed_step_output": ("printf 'report=%s", "printf 'rep=%s", "output transport NOT_RUN"),
        }
        for name, (old, new, expected) in breaks.items():
            self.assertEqual(source.count(old), 2, name)
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / shadow.name
                path.write_text(source.replace(old, new), encoding="utf-8")
                for flags in ([], ["-O"]):
                    with self.subTest(defect=name, flags=flags):
                        run = subprocess.run([sys.executable, *flags, str(HERE / "check_workflows.py"), str(path)],
                                             cwd=ROOT, capture_output=True, text=True, timeout=300)
                        self.assertEqual(run.returncode, 1, run.stdout[-2000:])
                        problems = " | ".join(json.loads(run.stdout)["reports"][0]["problems"])
                        self.assertIn(expected, problems)

    def run_checker(self, flags, *paths):
        run = subprocess.run([sys.executable, *flags, str(HERE / "check_workflows.py"), *map(str, paths)],
                             cwd=ROOT, capture_output=True, text=True, timeout=300)
        return run.returncode, json.loads(run.stdout)

    def test_arguments_resolve_through_declared_env(self):
        # Template 04 passes the matrix value through PATTERN. The checker must use what the
        # environment binds, not the matrix values it happens to find nearby.
        matrix = ROOT / "workflows" / "04-bounded-matrix.yml"
        source = matrix.read_text(encoding="utf-8")
        breaks = {
            "literal_binding": ("PATTERN: ${{ matrix.pattern }}", "PATTERN: nonexistent",
                                "fixture command failed: proofs/patterns.py nonexistent"),
            "unbound_variable": ("PATTERN: ${{ matrix.pattern }}", "OTHER: ${{ matrix.pattern }}",
                                 "argument binding NOT_RUN"),
        }
        for name, (old, new, expected) in breaks.items():
            self.assertEqual(source.count(old), 1, name)
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / matrix.name
                path.write_text(source.replace(old, new), encoding="utf-8")
                for flags in ([], ["-O"]):
                    with self.subTest(defect=name, flags=flags):
                        code, report = self.run_checker(flags, path)
                        self.assertEqual(code, 1)
                        self.assertIn(expected, " | ".join(report["reports"][0]["problems"]))

    def test_declared_command_is_executed_whole(self):
        # The whole simple command runs, including arguments after the first, through the
        # step's own shell script rather than a reconstructed command line.
        source = BASE.read_text(encoding="utf-8")
        old, new = "proofs/patterns.py assurance", "proofs/patterns.py assurance --bogus"
        self.assertEqual(source.count(old), 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / BASE.name
            path.write_text(source.replace(old, new), encoding="utf-8")
            for flags in ([], ["-O"]):
                with self.subTest(flags=flags):
                    code, report = self.run_checker(flags, path)
                    self.assertEqual(code, 1)
                    self.assertIn("fixture command failed: proofs/patterns.py assurance --bogus",
                                  " | ".join(report["reports"][0]["problems"]))

    def test_job_order_follows_needs_not_file_order(self):
        import yaml
        shadow = ROOT / "workflows" / "18-shadow-migration.yml"
        text = shadow.read_text(encoding="utf-8")
        doc = yaml.safe_load(text)
        doc["jobs"] = dict(reversed(list(doc["jobs"].items())))
        self.assertEqual(list(doc["jobs"])[0], "compare")
        header = text.splitlines()[0] + "\n"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / shadow.name
            path.write_text(header + yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
            for flags in ([], ["-O"]):
                with self.subTest(flags=flags):
                    code, report = self.run_checker(flags, path)
                    self.assertEqual(code, 0, report["reports"][0]["problems"])
                    self.assertIn("proofs/shadow_compare.py compare -> 0", report["reports"][0]["notes"]["fixture_runs"])

    def test_unwrapped_always_is_still_a_gate(self):
        # GitHub accepts `if: always()` without ${{ }}; the gate must still be checked.
        source = BASE.read_text(encoding="utf-8")
        planted = source.replace("    if: ${{ always() }}\n", "    if: always()\n", 1).replace(GATE, "run: exit 0", 1)
        self.assertNotEqual(planted, source)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / BASE.name
            path.write_text(planted, encoding="utf-8")
            for flags in ([], ["-O"]):
                with self.subTest(flags=flags):
                    code, report = self.run_checker(flags, "--no-execute", path)
                    self.assertNotEqual(code, 0)
                    self.assertTrue(any("gate admits" in p for p in report["reports"][0]["problems"]),
                                    report["reports"][0]["problems"])

    def test_fixtures_run_in_the_checking_mode(self):
        # A check run under -O must run its fixtures under -O, or the optimized receipt
        # would only repeat normal-mode execution.
        probe = ("import sys; sys.path.insert(0, sys.argv[1]); import check_workflows as c; "
                 "print(c.run_step(\"python -c 'import sys; sys.exit(sys.flags.optimize)'\", {})[0])")
        for flags, expected in (([], "0"), (["-O"], "1")):
            with self.subTest(flags=flags):
                run = subprocess.run([sys.executable, *flags, "-c", probe, str(HERE)],
                                     cwd=ROOT, capture_output=True, text=True, timeout=60)
                self.assertEqual(run.stdout.strip(), expected, run.stderr)

    def test_matrix_values_are_shared_across_env(self):
        # Two variables bound to the same matrix key take the same value in each matrix job.
        matrix = ROOT / "workflows" / "04-bounded-matrix.yml"
        source = matrix.read_text(encoding="utf-8")
        old = '          PATTERN: ${{ matrix.pattern }}\n        run: python proofs/patterns.py "$PATTERN"'
        new = ('          PATTERN: ${{ matrix.pattern }}\n          OTHER: ${{ matrix.pattern }}\n'
               '        run: test "$PATTERN" = "$OTHER" && python proofs/patterns.py "$PATTERN"')
        self.assertEqual(source.count(old), 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / matrix.name
            path.write_text(source.replace(old, new), encoding="utf-8")
            for flags in ([], ["-O"]):
                with self.subTest(flags=flags):
                    code, report = self.run_checker(flags, path)
                    self.assertEqual(code, 0, report["reports"][0]["problems"])
                    self.assertEqual(len(report["reports"][0]["notes"]["fixture_runs"]), 3)

    def test_reusable_fixture_runs_with_caller_inputs(self):
        callee = ROOT / "workflows" / "09-reusable-qualify.yml"
        caller = ROOT / "workflows" / "10-reusable-caller.yml"
        for flags in ([], ["-O"]):
            with self.subTest(case="pair", flags=flags):
                code, report = self.run_checker(flags, callee, caller)
                self.assertEqual(code, 0, report)
                alone, called = report["reports"]
                self.assertEqual(alone["notes"].get("fixture_runs"), None)
                self.assertTrue(alone["notes"]["fixture_not_run"])
                self.assertEqual(called["notes"]["fixture_runs"], ["09-reusable-qualify.yml: proofs/patterns.py assurance -> 0"])
            with self.subTest(case="callee_reads_wrong_input", flags=flags), tempfile.TemporaryDirectory() as tmp:
                broken = callee.read_text(encoding="utf-8").replace("inputs.pattern }}", "inputs.patern }}")
                (Path(tmp) / callee.name).write_text(broken, encoding="utf-8")
                (Path(tmp) / caller.name).write_text(caller.read_text(encoding="utf-8"), encoding="utf-8")
                code, report = self.run_checker(flags, Path(tmp) / caller.name)
                self.assertEqual(code, 1)
                self.assertIn("argument binding NOT_RUN", " | ".join(report["reports"][0]["problems"]))

    def planted(self, template, pairs, *flags_extra):
        source = (ROOT / "workflows" / template).read_text(encoding="utf-8")
        for old, new, count in pairs:
            self.assertEqual(source.count(old), count, old)
            source = source.replace(old, new)
        results = []
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / template
            path.write_text(source, encoding="utf-8")
            for flags in ([], ["-O"]):
                results.append((flags, *self.run_checker(flags, *flags_extra, path)))
        return results

    def test_nondefault_working_directory_or_shell_is_not_run(self):
        # A fixture step's command is executed from the repository root with bash; a step,
        # job or workflow that sets another working directory or shell is NOT_RUN, not
        # executed in a context that differs from the declared one.
        step = '        run: python proofs/patterns.py "$PATTERN"\n'
        job = "    timeout-minutes: 5\n"
        top = "jobs:\n"
        cases = {
            "step_directory": [(step, "        working-directory: proofs\n" + step, 1)],
            "job_directory": [(job, job + "    defaults:\n      run:\n        working-directory: proofs\n", 1)],
            "workflow_directory": [(top, "defaults:\n  run:\n    working-directory: proofs\n" + top, 1)],
            "step_shell": [(step, "        shell: sh\n" + step, 1)],
        }
        for case, pairs in cases.items():
            for flags, code, report in self.planted("04-bounded-matrix.yml", pairs):
                with self.subTest(case=case, flags=flags):
                    problems = " | ".join(report["reports"][0]["problems"])
                    self.assertEqual(code, 1, report)
                    self.assertIn("NOT_RUN", problems)
                    self.assertFalse(report["reports"][0]["notes"].get("fixture_runs"))

    def test_gate_step_in_another_directory_or_shell_is_not_run(self):
        # The truth table runs gate scripts from the repository root with bash, so a gate
        # whose step, job or workflow declares another directory or shell is NOT_RUN.
        step = "        run: test \"$ASSURANCE\" = success"
        job = "  gate:\n    if: ${{ always() }}\n"
        top = "jobs:\n"
        cases = {
            "step_directory": [(step, "        working-directory: nonexistent\n" + step, 1)],
            "job_directory": [(job, job + "    defaults:\n      run:\n        working-directory: nonexistent\n", 1)],
            "workflow_directory": [(top, "defaults:\n  run:\n    working-directory: nonexistent\n" + top, 1)],
            "step_shell": [(step, "        shell: sh\n" + step, 1)],
        }
        for case, pairs in cases.items():
            for flags, code, report in self.planted("03-required-fanin.yml", pairs):
                with self.subTest(case=case, flags=flags):
                    problems = " | ".join(report["reports"][0]["problems"])
                    self.assertEqual(code, 1, report)
                    self.assertIn("gate step", problems)
                    self.assertIn("NOT_RUN", problems)

    def test_gate_without_a_run_step_is_not_run(self):
        # A gate with no script checks nothing, so an always() job would pass whatever
        # its dependencies did; that is a problem, not a note.
        step = ("      - name: Require all obligations\n"
                "        env:\n"
                "          ASSURANCE: ${{ needs.assurance.result }}\n"
                "          DEPENDENCIES: ${{ needs.dependencies.result }}\n"
                "        run: test \"$ASSURANCE\" = success && test \"$DEPENDENCIES\" = success\n")
        checkout = ("      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4\n"
                    "        with:\n          persist-credentials: false\n")
        for flags, code, report in self.planted("03-required-fanin.yml", [(step, checkout, 1)]):
            with self.subTest(flags=flags):
                problems = " | ".join(report["reports"][0]["problems"])
                self.assertEqual(code, 1, report)
                self.assertIn("no run step", problems)
                self.assertIn("NOT_RUN", problems)

    def test_callee_problems_reach_the_caller(self):
        # A callee whose fixture cannot run under the caller's inputs makes the caller fail,
        # whatever the callee's problem is called, and its NOT_RUN notes are kept.
        callee = ROOT / "workflows" / "09-reusable-qualify.yml"
        caller = ROOT / "workflows" / "10-reusable-caller.yml"
        runner = "    runs-on: ubuntu-latest\n"
        blocked = callee.read_text(encoding="utf-8").replace(
            runner, "    if: ${{ github.event_name == 'push' }}\n" + runner, 1)
        for flags in ([], ["-O"]):
            with self.subTest(flags=flags), tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / callee.name).write_text(blocked, encoding="utf-8")
                (Path(tmp) / caller.name).write_text(caller.read_text(encoding="utf-8"), encoding="utf-8")
                code, report = self.run_checker(flags, Path(tmp) / caller.name)
                problems = " | ".join(report["reports"][0]["problems"])
                self.assertEqual(code, 1, report)
                self.assertIn("09-reusable-qualify.yml via 'verify'", problems)
                self.assertIn("is not evaluated by the checker", problems)
                self.assertFalse(report["reports"][0]["notes"].get("fixture_runs"))

    def test_reusable_call_respects_the_caller_entry_state(self):
        # GitHub skips a reusable call whose job needs a job that failed, was skipped or whose
        # success the checker cannot establish, so the callee's fixtures are NOT_RUN.
        callee = ROOT / "workflows" / "09-reusable-qualify.yml"
        caller = ROOT / "workflows" / "10-reusable-caller.yml"
        source = caller.read_text(encoding="utf-8")
        verify = "  verify:\n    uses: ./.github/workflows/09-reusable-qualify.yml\n"
        self.assertEqual(source.count(verify), 1)
        cases = {
            "unsettled": ("", "does not execute"),
            "failed": ("    if: ${{ github.event_name == 'push' }}\n", "is not entered"),
        }
        for case, (condition, reason) in cases.items():
            prepare = ("  prepare:\n" + condition + "    runs-on: ubuntu-latest\n"
                       "    timeout-minutes: 5\n    steps:\n      - run: exit 1\n")
            planted = source.replace(verify, prepare + verify.replace("    uses:", "    needs: prepare\n    uses:"))
            for flags in ([], ["-O"]):
                with self.subTest(case=case, flags=flags), tempfile.TemporaryDirectory() as tmp:
                    (Path(tmp) / callee.name).write_text(callee.read_text(encoding="utf-8"), encoding="utf-8")
                    (Path(tmp) / caller.name).write_text(planted, encoding="utf-8")
                    code, report = self.run_checker(flags, Path(tmp) / caller.name)
                    notes = report["reports"][0]["notes"]
                    self.assertFalse(notes.get("fixture_runs"), notes)
                    held = [n for n in notes.get("fixture_not_run", [])
                            if n.startswith("09-reusable-qualify.yml via 'verify'")]
                    self.assertTrue(held, notes)
                    self.assertIn(reason, held[0])
                    if case == "unsettled":
                        self.assertEqual(code, 0, report["reports"][0]["problems"])
                        self.assertIn("verify", notes["unsettled_jobs"])

    def test_failing_step_before_a_fixture_is_not_bypassed(self):
        # A step the checker does not execute could fail and skip the fixture after it, so that
        # fixture is NOT_RUN, and `compare`, which needs its job, is not run either.
        observe = "      - id: observe\n"
        for flags, code, report in self.planted("18-shadow-migration.yml",
                                                [(observe, "      - run: exit 1\n" + observe, 2)]):
            with self.subTest(flags=flags):
                problems = " | ".join(report["reports"][0]["problems"])
                self.assertEqual(code, 1)
                notes = report["reports"][0]["notes"]
                self.assertIn("follows a step the checker does not execute", problems)
                self.assertFalse(notes.get("fixture_runs"))
                self.assertTrue(any(n.startswith("proofs/shadow_compare.py compare") for n in notes["fixture_not_run"]))

    def test_failing_step_after_a_producer_fixture_holds_back_dependents(self):
        # A step the checker does not execute after a producer's fixture decides whether the
        # producer succeeds, and GitHub runs `compare` only if both producers succeed, so
        # `compare` is NOT_RUN rather than executed on the captured outputs.
        write = "          printf 'report=%s\\n' \"$report\" >> \"$GITHUB_OUTPUT\"\n"
        for flags, code, report in self.planted("18-shadow-migration.yml",
                                                [(write, write + "      - run: exit 1\n", 2)]):
            with self.subTest(flags=flags):
                notes = report["reports"][0]["notes"]
                ran = " | ".join(notes.get("fixture_runs", []))
                self.assertIn("shadow_compare.py incumbent -> 0", ran)
                self.assertNotIn("shadow_compare.py compare", ran)
                held = [n for n in notes["fixture_not_run"] if n.startswith("proofs/shadow_compare.py compare")]
                self.assertTrue(held, notes)
                self.assertIn("does not execute", held[0])
                self.assertIn("compare", notes["unsettled_jobs"])

    def test_unevaluated_job_condition_is_not_qualified(self):
        # A job condition the checker cannot evaluate leaves the job's fixtures NOT_RUN.
        timeout = "    timeout-minutes: 5\n    outputs:\n"
        cond = "    if: ${{ github.event_name == 'push' }}\n" + timeout
        for flags, code, report in self.planted("18-shadow-migration.yml", [(timeout, cond, 2)]):
            with self.subTest(flags=flags):
                problems = " | ".join(report["reports"][0]["problems"])
                self.assertEqual(code, 1)
                self.assertIn("is not evaluated by the checker", problems)
                self.assertFalse(report["reports"][0]["notes"].get("fixture_runs"))

    def test_condition_on_a_resolved_output_is_evaluated(self):
        needs = "    needs: [incumbent, candidate]\n"
        for op, runs in (("==", False), ("!=", True)):
            cond = needs + "    if: ${{ needs.incumbent.outputs.report " + op + " 'never' }}\n"
            for flags, code, report in self.planted("18-shadow-migration.yml", [(needs, cond, 1)]):
                with self.subTest(op=op, flags=flags):
                    self.assertEqual(code, 0, report["reports"][0]["problems"])
                    ran = " | ".join(report["reports"][0]["notes"]["fixture_runs"])
                    self.assertEqual("shadow_compare.py compare -> 0" in ran, runs)
                    if not runs:
                        self.assertIn("compare", report["reports"][0]["notes"]["skipped_jobs"])

    def test_output_comparison_ignores_case_as_github_does(self):
        # GitHub compares strings without regard to case, so an output of MATCH equals 'match'.
        write = "          printf 'report=%s\\n' \"$report\" >> \"$GITHUB_OUTPUT\"\n"
        outputs = "      report: ${{ steps.observe.outputs.report }}\n    steps:\n"
        needs = "    needs: [incumbent, candidate]\n"
        for op, runs in (("==", True), ("!=", False)):
            cond = needs + "    if: ${{ needs.incumbent.outputs.verdict " + op + " 'match' }}\n"
            pairs = [(write, write + "          printf 'verdict=MATCH\\n' >> \"$GITHUB_OUTPUT\"\n", 2),
                     (outputs, "      report: ${{ steps.observe.outputs.report }}\n"
                               "      verdict: ${{ steps.observe.outputs.verdict }}\n    steps:\n", 2),
                     (needs, cond, 1)]
            for flags, code, report in self.planted("18-shadow-migration.yml", pairs):
                with self.subTest(op=op, flags=flags):
                    self.assertEqual(code, 0, report["reports"][0]["problems"])
                    ran = " | ".join(report["reports"][0]["notes"]["fixture_runs"])
                    self.assertEqual("shadow_compare.py compare -> 0" in ran, runs, ran)

    def test_routed_jobs_wait_on_the_unexecuted_classifier(self):
        # Template 05's route job computes its output with a script the checker does not
        # execute, so whether `route` succeeds, and GitHub runs the routed jobs at all, is not
        # established: their fixtures are NOT_RUN and the report says why.
        routing = ROOT / "workflows" / "05-scoped-routing.yml"
        for flags in ([], ["-O"]):
            with self.subTest(flags=flags):
                code, report = self.run_checker(flags, routing)
                self.assertEqual(code, 0, report["reports"][0]["problems"])
                notes = report["reports"][0]["notes"]
                self.assertFalse(notes.get("fixture_runs"))
                self.assertEqual(sorted(notes["unsettled_jobs"]), ["docs", "full", "route"])
                self.assertEqual(len(notes["fixture_not_run"]), 3)

    def test_dependents_of_an_unqualified_job_are_not_run(self):
        # When a producer fails, GitHub skips the job that needs it; its fixture is not run.
        old = "report=$(python proofs/shadow_compare.py incumbent) || exit 1"
        new = "report=$(python proofs/shadow_compare.py incumbent --bogus) || exit 1"
        for flags, code, report in self.planted("18-shadow-migration.yml", [(old, new, 1)]):
            with self.subTest(flags=flags):
                notes = report["reports"][0]["notes"]
                self.assertEqual(code, 1)
                self.assertNotIn("output transport", " | ".join(report["reports"][0]["problems"]))
                self.assertTrue(any(n.startswith("proofs/shadow_compare.py compare") for n in notes["fixture_not_run"]))

    def test_unlisted_template_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "99-unlisted.yml"
            path.write_text(BASE.read_text(encoding="utf-8"), encoding="utf-8")
            code, report = check([], path)
            self.assertEqual(code, 1)
            self.assertIn("not listed", " ".join(report["reports"][0]["problems"]))


if __name__ == "__main__":
    unittest.main()
