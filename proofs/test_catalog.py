"""Planted-defect checks for proofs/catalog.py in normal and optimized modes."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

try:
    import yaml  # noqa: F401
    HAVE_YAML = True
except ImportError:
    HAVE_YAML = False

if HAVE_YAML:
    import catalog


@unittest.skipUnless(HAVE_YAML, "PyYAML is not installed")
class CatalogDefects(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / "workflows", self.root / "workflows")
        shutil.copytree(ROOT / "docs", self.root / "docs")
        shutil.copytree(ROOT / "proofs", self.root / "proofs", ignore=shutil.ignore_patterns("__pycache__"))
        (self.root / "proofs" / "results").mkdir(parents=True, exist_ok=True)
        (self.root / "proofs" / "results" / "hosted-catalog.json").unlink(missing_ok=True)
        self.registry_path = self.root / "workflows" / "catalog.json"
        self.registry = json.loads(self.registry_path.read_text(encoding="utf-8"))

    def tearDown(self):
        self.tmp.cleanup()

    def save(self):
        self.registry_path.write_text(json.dumps(self.registry, indent=2), encoding="utf-8")

    def problems(self):
        rows, problems, _ = catalog.build(self.root)
        catalog.check_links(problems, self.root)
        return rows, problems

    def assert_problem(self, fragment):
        _, problems = self.problems()
        self.assertTrue(any(fragment in p for p in problems), f"{fragment!r} not in {problems}")

    def record(self, name, runs):
        data = (self.root / "workflows" / name).read_bytes()
        doc = catalog.cw.load_yaml().safe_load(data)
        return {"blob": catalog.blob(data), "inputs": catalog.input_blobs(self.root, doc),
                "runs": [{"jobs": jobs} for jobs in runs]}

    def receipt(self, name, *runs):
        record = {"candidate": "0" * 40, "date": "2026-12-12", "templates": {name: self.record(name, runs)}}
        (self.root / "proofs" / "results" / "hosted-catalog.json").write_text(json.dumps(record), encoding="utf-8")

    def add_record(self, name, jobs):
        path = self.root / "proofs" / "results" / "hosted-catalog.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["templates"][name] = self.record(name, [jobs])
        path.write_text(json.dumps(record), encoding="utf-8")

    def status(self, name):
        return self.hosted(name)[0]

    def hosted(self, name):
        rows, _ = self.problems()
        return next((r["hosted"], r["hosted_detail"]) for r in rows if r["file"] == name)

    def edit(self, rel, text=None):
        path = self.root / rel
        path.write_text(text if text is not None else path.read_text(encoding="utf-8") + "# edited\n", encoding="utf-8")

    def test_repository_catalog_is_clean(self):
        rows, problems = self.problems()
        self.assertEqual(problems, [])
        self.assertEqual(len(rows), len(list((ROOT / "workflows").glob("*.yml"))))

    def test_blob_matches_git(self):
        self.assertEqual(catalog.blob(b"hello\n"), "ce013625030ba8dba906f756967f9e9ca394464a")

    def test_template_without_entry(self):
        shutil.copy(self.root / "workflows" / "01-serial-baseline.yml", self.root / "workflows" / "99-unlisted.yml")
        self.assert_problem("99-unlisted.yml: template has no registry entry")

    def test_entry_without_template(self):
        self.registry["templates"]["99-ghost.yml"] = self.registry["templates"]["01-serial-baseline.yml"]
        self.save()
        self.assert_problem("99-ghost.yml: registry entry has no template")

    def test_obligation_is_not_a_job(self):
        self.registry["templates"]["03-required-fanin.yml"]["obligations"].append("absent")
        self.save()
        self.assert_problem("obligation 'absent' is not a job")

    def test_effect_template_cancels_in_progress(self):
        path = self.root / "workflows" / "08-serialized-effect.yml"
        text = path.read_text(encoding="utf-8")
        self.assertIn("cancel-in-progress: false", text)
        path.write_text(text.replace("cancel-in-progress: false", "cancel-in-progress: true"), encoding="utf-8")
        self.assert_problem("effect-shaped template cancels in-progress runs")

    def test_environment_without_effect_flag(self):
        self.registry["templates"]["20-delivery-vs-deployment.yml"]["effect"] = False
        self.save()
        self.assert_problem("binds an environment but the registry does not mark it as an effect")

    def test_broken_link(self):
        readme = self.root / "workflows" / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\n[gone](99-gone.yml)\n", encoding="utf-8")
        self.assert_problem("workflows/README.md: broken link 99-gone.yml")

    def test_template_installed_as_active_workflow(self):
        active = self.root / ".github" / "workflows"
        active.mkdir(parents=True)
        shutil.copy(self.root / "workflows" / "07-latest-advisory.yml", active / "07-latest-advisory.yml")
        self.assert_problem("installed as an active workflow")

    def test_related_template_missing(self):
        self.registry["templates"]["02-parallel-fanout.yml"]["related"]["99-gone.yml"] = "x"
        self.save()
        self.assert_problem("related template '99-gone.yml' does not exist")

    def test_hosted_exclusion_needs_reason(self):
        self.registry["templates"]["20-delivery-vs-deployment.yml"]["hosted"] = {"run": False}
        self.save()
        self.assert_problem("hosted run excluded without a recorded reason")

    def test_untested_claim(self):
        self.registry["templates"]["13-build-once-promote.yml"]["hosted"] = {"run": False, "reason": "x"}
        self.save()
        self.assert_problem("13-build-once-promote.yml: no local fixture and no hosted run")

    def test_negative_control_that_passed(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "success"})
        path = self.root / "proofs" / "results" / "hosted-catalog.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["negative_controls"] = {"neg-03-required-fanin.yml": {
            "source": "03-required-fanin.yml", "runs": [{"conclusion": "success", "jobs": {"gate": "success"}}]}}
        path.write_text(json.dumps(record), encoding="utf-8")
        self.assert_problem("negative control did not fail")

    def with_real_controls(self, edit):
        real = json.loads((ROOT / "proofs" / "results" / "hosted-catalog.json").read_text(encoding="utf-8"))
        self.receipt("01-serial-baseline.yml", {"qualify": "success"})
        path = self.root / "proofs" / "results" / "hosted-catalog.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["negative_controls"] = real["negative_controls"]
        edit(record["negative_controls"])
        path.write_text(json.dumps(record), encoding="utf-8")

    def test_recorded_negative_controls_meet_their_registered_expectations(self):
        self.with_real_controls(lambda controls: None)
        _, problems = self.problems()
        self.assertEqual([p for p in problems if p.startswith("neg-")], [])

    def test_negative_control_whose_gate_passed(self):
        # The planted failure alone fails the workflow; the receipt must also show the gate rejecting it.
        seen = {}
        def edit(controls):
            run = controls["neg-03-required-fanin.yml"]["runs"][0]
            run["jobs"]["gate"] = "success"
            seen["run_id"] = run["run_id"]
        self.with_real_controls(edit)
        self.assert_problem(f"neg-03-required-fanin.yml: run {seen['run_id']} job 'gate' concluded 'success', expected 'failure'")

    def test_negative_control_whose_consumer_ran(self):
        def edit(controls):
            controls["neg-13-build-once-promote.yml"]["runs"][0]["jobs"]["promote"] = "success"
        self.with_real_controls(edit)
        self.assert_problem("job 'promote' concluded 'success', expected 'skipped'")

    def test_negative_control_without_a_registered_expectation(self):
        def edit(controls):
            controls["neg-99-extra.yml"] = dict(controls["neg-03-required-fanin.yml"])
        self.with_real_controls(edit)
        self.assert_problem("neg-99-extra.yml: negative control has no registered expectation")

    def test_registered_negative_control_missing_from_the_receipt(self):
        self.with_real_controls(lambda controls: controls.pop("neg-10-reusable-caller.yml"))
        self.assert_problem("neg-10-reusable-caller.yml: registered negative control has no hosted run")

    def test_no_receipt_is_not_run(self):
        self.assertEqual(self.status("01-serial-baseline.yml"), "NOT_RUN")

    def test_matching_receipt_passes(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "success"})
        self.assertEqual(self.status("01-serial-baseline.yml"), "PASS")

    def test_record_with_its_own_candidate_reports_it(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "success"})
        path = self.root / "proofs" / "results" / "hosted-catalog.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["templates"]["01-serial-baseline.yml"].update(candidate="ab" * 20, date="2026-12-14")
        path.write_text(json.dumps(record), encoding="utf-8")
        self.assertEqual(self.hosted("01-serial-baseline.yml"), ("PASS", "abababa, 2026-12-14"))

    def test_expected_skip_passes(self):
        self.receipt("05-scoped-routing.yml", {"route": "success", "docs": "skipped", "full": "success", "gate": "success"})
        self.assertEqual(self.status("05-scoped-routing.yml"), "PASS")

    def test_changed_template_is_stale(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "success"})
        path = self.root / "workflows" / "01-serial-baseline.yml"
        path.write_text(path.read_text(encoding="utf-8") + "# edited\n", encoding="utf-8")
        self.assertEqual(self.status("01-serial-baseline.yml"), "STALE")

    def test_conclusion_differs_from_expectation(self):
        self.receipt("05-scoped-routing.yml", {"route": "success", "docs": "success", "full": "success", "gate": "success"})
        self.assertEqual(self.status("05-scoped-routing.yml"), "FAIL")
        self.assert_problem("does not match the registered expectation")

    FANIN = {"assurance": "success", "dependencies": "success", "gate": "success"}

    def test_later_run_cannot_hide_a_failure(self):
        self.receipt("03-required-fanin.yml", dict(self.FANIN, dependencies="failure", gate="failure"), self.FANIN)
        self.assertEqual(self.status("03-required-fanin.yml"), "FAIL")
        self.assert_problem("hosted run 1 does not match")

    def test_every_run_matching_passes(self):
        self.receipt("03-required-fanin.yml", self.FANIN, self.FANIN)
        self.assertEqual(self.status("03-required-fanin.yml"), "PASS")

    def test_partial_receipt_is_not_a_pass(self):
        self.receipt("03-required-fanin.yml", {"gate": "success"})
        self.assertEqual(self.status("03-required-fanin.yml"), "FAIL")
        self.assert_problem("missing ['assurance', 'dependencies']")

    def test_every_matrix_leg_is_required(self):
        legs = {f"qualify ({os})": "success" for os in ("ubuntu-latest", "windows-latest", "macos-latest")}
        self.receipt("14-cross-platform-equivalence.yml", {"qualify (ubuntu-latest)": "success"})
        self.assertEqual(self.status("14-cross-platform-equivalence.yml"), "FAIL")
        self.receipt("14-cross-platform-equivalence.yml", legs)
        self.assertEqual(self.status("14-cross-platform-equivalence.yml"), "PASS")

    def test_reusable_callee_jobs_are_required(self):
        self.receipt("10-reusable-caller.yml", {"gate": "success"})
        self.add_record("09-reusable-qualify.yml", {"qualify": "success"})
        self.assertEqual(self.status("10-reusable-caller.yml"), "FAIL")
        self.assert_problem("missing ['verify / qualify']")
        self.receipt("10-reusable-caller.yml", {"verify / qualify": "success", "gate": "success"})
        self.add_record("09-reusable-qualify.yml", {"qualify": "success"})
        self.assertEqual(self.status("10-reusable-caller.yml"), "PASS")

    def test_changed_callee_makes_caller_stale(self):
        caller = {"verify / qualify": "success", "gate": "success"}
        self.receipt("10-reusable-caller.yml", caller)
        self.assertEqual(self.status("10-reusable-caller.yml"), "STALE")  # no record of the callee's bytes
        self.add_record("09-reusable-qualify.yml", {"qualify": "success"})
        callee = self.root / "workflows" / "09-reusable-qualify.yml"
        self.assertEqual(self.status("10-reusable-caller.yml"), "PASS")
        callee.write_text(callee.read_text(encoding="utf-8") + "# edited\n", encoding="utf-8")
        self.assertEqual(self.status("10-reusable-caller.yml"), "STALE")
        self.assertEqual(self.status("09-reusable-qualify.yml"), "STALE")

    def test_changed_executed_module_is_stale(self):
        self.receipt("03-required-fanin.yml", self.FANIN)
        self.assertEqual(self.status("03-required-fanin.yml"), "PASS")
        self.edit("proofs/patterns.py", "raise SystemExit(1)\n")
        status, detail = self.hosted("03-required-fanin.yml")
        self.assertEqual(status, "STALE")
        self.assertIn("proofs/patterns.py", detail)

    def test_changed_discovered_test_is_stale(self):
        self.receipt("25-interval-accounting.yml", {"demonstrate": "success"})
        self.assertEqual(self.status("25-interval-accounting.yml"), "PASS")
        self.edit("proofs/test_intervals.py")
        self.assertEqual(self.status("25-interval-accounting.yml"), "STALE")

    def test_changed_data_file_read_by_a_test_is_stale(self):
        self.receipt("30-admission-queues.yml", {"demonstrate": "success"})
        self.edit("proofs/results/admission-queues.json", "{}\n")
        self.assertEqual(self.status("30-admission-queues.yml"), "STALE")

    def test_changed_file_named_in_a_step_is_stale(self):
        self.receipt("34-lifecycle-economics.yml", {"demonstrate": "success"})
        self.edit("proofs/results/lifecycle-economics-sweep.csv")
        self.assertEqual(self.status("34-lifecycle-economics.yml"), "STALE")

    def test_changed_import_dependency_is_stale(self):
        self.receipt("34-lifecycle-economics.yml", {"demonstrate": "success"})
        self.assertEqual(self.status("34-lifecycle-economics.yml"), "PASS")
        self.edit("proofs/intervals.py")
        self.assertEqual(self.status("34-lifecycle-economics.yml"), "STALE")

    def test_removed_executed_file_is_stale(self):
        self.receipt("03-required-fanin.yml", self.FANIN)
        (self.root / "proofs" / "patterns.py").unlink()
        status, detail = self.hosted("03-required-fanin.yml")
        self.assertEqual(status, "STALE")
        self.assertIn("proofs/patterns.py was removed", detail)

    def test_recorded_file_no_longer_reached_is_stale(self):
        self.receipt("34-lifecycle-economics.yml", {"demonstrate": "success"})
        path = self.root / "proofs" / "results" / "hosted-catalog.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["templates"]["34-lifecycle-economics.yml"]["inputs"]["proofs/README.md"] = "0" * 40
        path.write_text(json.dumps(record), encoding="utf-8")
        status, detail = self.hosted("34-lifecycle-economics.yml")
        self.assertEqual(status, "STALE")
        self.assertIn("proofs/README.md is no longer reached", detail)

    def test_unrelated_file_change_keeps_pass(self):
        self.receipt("25-interval-accounting.yml", {"demonstrate": "success"})
        self.edit("proofs/patterns.py")
        self.assertEqual(self.status("25-interval-accounting.yml"), "PASS")

    def test_receipt_without_input_record_is_stale(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "success"})
        path = self.root / "proofs" / "results" / "hosted-catalog.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        del record["templates"]["01-serial-baseline.yml"]["inputs"]
        path.write_text(json.dumps(record), encoding="utf-8")
        status, detail = self.hosted("01-serial-baseline.yml")
        self.assertEqual(status, "STALE")
        self.assertIn("no hosted record of executed file proofs/patterns.py", detail)

    def test_changed_callee_executed_file_makes_caller_stale(self):
        self.receipt("10-reusable-caller.yml", {"verify / qualify": "success", "gate": "success"})
        self.add_record("09-reusable-qualify.yml", {"qualify": "success"})
        self.assertEqual(self.status("10-reusable-caller.yml"), "PASS")
        self.edit("proofs/patterns.py")
        self.assertEqual(self.status("10-reusable-caller.yml"), "STALE")

    def test_executed_inputs_follow_modules_discovery_and_names(self):
        doc = {"jobs": {"a": {"steps": [
            {"run": "python - <<'PY'\nfrom proofs.intervals import f\nPY"},
            {"run": "python -m unittest discover -s proofs -p test_shadow_compare.py"},
            {"run": "cat ../outside.txt proofs/README.md"}]}}}
        found = catalog.executed_inputs(self.root, doc)
        for path in ("proofs/intervals.py", "proofs/test_shadow_compare.py", "proofs/shadow_compare.py",
                     "proofs/README.md"):
            self.assertIn(path, found)
        self.assertFalse(any(".." in p for p in found))
        self.assertEqual(catalog.executed_inputs(self.root, {"jobs": {"a": {"steps": [{"run": "echo hi"}]}}}), [])

    def test_executed_inputs_follow_imports(self):
        proofs = self.root / "proofs"
        (proofs / "zz_entry.py").write_text("import zz_first\nfrom proofs.zz_second import f\n", encoding="utf-8")
        (proofs / "zz_first.py").write_text("import zz_third\n", encoding="utf-8")
        (proofs / "zz_second.py").write_text("f = 1\n", encoding="utf-8")
        (proofs / "zz_third.py").write_text("", encoding="utf-8")
        found = catalog.executed_inputs(self.root, {"jobs": {"a": {"steps": [{"run": "python proofs/zz_entry.py"}]}}})
        self.assertEqual(found, ["proofs/zz_entry.py", "proofs/zz_first.py", "proofs/zz_second.py", "proofs/zz_third.py"])

    def test_unexpected_job_is_not_a_pass(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "success", "extra": "success"})
        self.assertEqual(self.status("01-serial-baseline.yml"), "FAIL")

    def test_receipt_without_runs_is_not_a_pass(self):
        self.receipt("01-serial-baseline.yml")
        self.assertEqual(self.status("01-serial-baseline.yml"), "FAIL")
        self.assert_problem("hosted receipt lists no runs")

    def test_underivable_job_name_is_not_a_pass(self):
        path = self.root / "workflows" / "01-serial-baseline.yml"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("  qualify:\n", "  qualify:\n    name: Qualify ${{ github.ref }}\n", 1), encoding="utf-8")
        self.receipt("01-serial-baseline.yml", {"Qualify refs/pull/1/merge": "success"})
        self.assertEqual(self.status("01-serial-baseline.yml"), "FAIL")
        self.assert_problem("hosted receipt cannot be checked")

    def test_failed_job_is_not_a_pass(self):
        self.receipt("01-serial-baseline.yml", {"qualify": "failure"})
        self.assertEqual(self.status("01-serial-baseline.yml"), "FAIL")

    def test_receipt_without_jobs_is_not_a_pass(self):
        self.receipt("01-serial-baseline.yml", {})
        self.assertEqual(self.status("01-serial-baseline.yml"), "FAIL")
        self.assert_problem("hosted receipt lists no jobs")


@unittest.skipUnless(HAVE_YAML, "PyYAML is not installed")
class CatalogCommand(unittest.TestCase):
    def test_rendered_matrix_is_current(self):
        flags = ["-O"] * sys.flags.optimize
        result = subprocess.run([sys.executable, *flags, str(HERE / "catalog.py"), "--check"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["problems"], [])

    def test_edited_matrix_is_out_of_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for part in ("workflows", "docs", "proofs"):
                shutil.copytree(ROOT / part, root / part, ignore=shutil.ignore_patterns("__pycache__"))
            matrix = root / "docs" / "catalog-qualification.md"
            matrix.write_text(matrix.read_text(encoding="utf-8").replace("NOT_RUN", "PASS", 1), encoding="utf-8")
            flags = ["-O"] * sys.flags.optimize
            result = subprocess.run([sys.executable, *flags, str(root / "proofs" / "catalog.py"), "--check"],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("is out of date", result.stdout)


if __name__ == "__main__":
    unittest.main()
