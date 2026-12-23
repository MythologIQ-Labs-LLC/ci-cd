"""Run the complete offline verification set and print a JSON receipt.

From the repository root: ``python proofs/verify_local.py``. Standard library
only, except that the workflow template check needs PyYAML and is reported
NOT_RUN without it. Every command runs in normal and optimized (-O) mode.
Exit status is 0 only when every executed check passes. A pass is local
constructed-fixture verification, not hosted GitHub Actions qualification.
"""
from __future__ import annotations

import json
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS = ROOT / "manuscript" / "book" / "practice" / "labs"
MODES = (("normal", []), ("optimized", ["-O"]))


def blob(path):
    try:
        return subprocess.run(["git", "hash-object", str(path)], cwd=ROOT, capture_output=True,
                              text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def head():
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                              text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def run(flags, args, cwd=ROOT, timeout=900):
    try:
        proc = subprocess.run([sys.executable, *flags, *args], cwd=cwd, capture_output=True,
                              text=True, timeout=timeout)
        return proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return "timeout", "", ""


def json_equal(text, expected_path):
    try:
        return json.loads(text) == json.loads(expected_path.read_text(encoding="utf-8"))
    except ValueError:
        return False


def main():
    checks = []

    def record(name, mode, ok, detail):
        checks.append(dict(check=name, mode=mode, status="PASS" if ok else "FAIL", detail=detail))

    for mode, flags in MODES:
        code, out, _ = run(flags, ["proofs/patterns.py", "all"])
        record("patterns.py all vs results/patterns.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "patterns.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/input_binding.py"])
        record("input_binding.py vs results/input-binding.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "input-binding.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/provenance_equivalence.py"])
        try:
            summary = json.loads(out)
            detail = f"exit={code}; executed={summary['executed']}; not_run={summary['not_run']}"
        except (ValueError, KeyError):
            detail = f"exit={code}"
        record("provenance_equivalence.py executed cases vs registered dispositions", mode, code == 0, detail)
        code, out, _ = run(flags, ["proofs/deployment_recovery.py"])
        record("deployment_recovery.py vs results/deployment-recovery.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "deployment-recovery.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/receiver_authority.py"])
        record("receiver_authority.py vs results/receiver-authority.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "receiver-authority.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/artifact_trust.py"])
        record("artifact_trust.py vs results/artifact-trust.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "artifact-trust.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/end_to_end.py"])
        record("end_to_end.py vs results/end-to-end.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "end-to-end.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/mechanism_comparison.py"])
        record("mechanism_comparison.py vs results/mechanism-comparison.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "mechanism-comparison.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/lifecycle_economics.py"])
        record("lifecycle_economics.py vs results/lifecycle-economics.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "lifecycle-economics.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/lifecycle_economics.py", "--sweep"])
        sweep = (ROOT / "proofs" / "results" / "lifecycle-economics-sweep.csv").read_text(encoding="utf-8")
        record("lifecycle_economics.py --sweep vs results/lifecycle-economics-sweep.csv", mode,
               code == 0 and out == sweep, f"exit={code}")
        code, out, _ = run(flags, ["proofs/pipeline_retries.py"])
        record("pipeline_retries.py vs results/pipeline-retries.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "pipeline-retries.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/admission_queues.py"])
        record("admission_queues.py vs results/admission-queues.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "admission-queues.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/cadence_treatments.py"])
        record("cadence_treatments.py vs results/cadence-treatments.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "cadence-treatments.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/detector_overlap.py"])
        record("detector_overlap.py vs results/detector-overlap.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "detector-overlap.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/bounded_fuzzing.py"])
        record("bounded_fuzzing.py vs results/bounded-fuzzing.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "bounded-fuzzing.json"), f"exit={code}")
        code, out, _ = run(flags, ["proofs/snapshot_coherence.py", "--exploratory"])
        record("snapshot_coherence.py vs results/snapshot-coherence.json", mode,
               code == 0 and json_equal(out, ROOT / "proofs" / "results" / "snapshot-coherence.json"), f"exit={code}")
        code, out, err = run(flags, ["-m", "unittest", "discover", "-s", "proofs", "-p", "test_*.py"])
        tail = (err.strip().splitlines() or ["no output"])[-1]
        skipped = "skipped" in err
        record("proof regression suites", mode, code == 0, f"exit={code}; {tail}" + ("; includes NOT_RUN skips" if skipped else ""))
        for lab in sorted(LABS.glob("*_lab.py")):
            expected = lab.with_name(lab.stem + "_expected.json")
            code, out, _ = run(flags, [lab.name], cwd=LABS)
            record(f"lab {lab.name} vs {expected.name}", mode, code == 0 and json_equal(out, expected), f"exit={code}")
        code, out, _ = run(flags, ["proofs/check_workflows.py"])
        if code == 2:
            checks.append(dict(check="workflow templates", mode=mode, status="NOT_RUN", detail="PyYAML unavailable"))
        else:
            record("workflow templates (static + local fixtures)", mode, code == 0, f"exit={code}")
        code, out, _ = run(flags, ["proofs/catalog.py", "--check"])
        if code == 2:
            checks.append(dict(check="workflow catalog", mode=mode, status="NOT_RUN", detail="PyYAML unavailable"))
        else:
            hosted = json.loads(out).get("hosted", {}) if code in (0, 1) else {}
            record("workflow catalog (registry, links, rendered matrix)", mode, code == 0,
                   f"exit={code}; hosted " + ", ".join(f"{k} {v}" for k, v in sorted(hosted.items())))
    sources = sorted([*ROOT.glob("proofs/*.py"), *ROOT.glob("proofs/results/*.json"), *LABS.glob("*_lab*"),
                      *ROOT.glob("workflows/*.yml"), *ROOT.glob("workflows/catalog.json")])
    receipt = dict(
        scope="offline constructed-fixture verification; hosted GitHub Actions NOT_RUN",
        head=head(),
        python=platform.python_version(),
        implementation=platform.python_implementation(),
        platform=platform.platform(),
        checks=checks,
        summary={s: sum(c["status"] == s for c in checks) for s in ("PASS", "FAIL", "NOT_RUN")},
        sources={str(p.relative_to(ROOT)): blob(p) for p in sources},
    )
    print(json.dumps(receipt, indent=2))
    return 1 if receipt["summary"]["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
