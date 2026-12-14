#!/usr/bin/env python3
"""Check the workflow catalog registry and render the catalog qualification matrix.

The registry (workflows/catalog.json) states what each template claims and how it is
qualified. This script checks the registry against the templates themselves, checks that
the templates stay inactive and that documentation links resolve, binds hosted receipts
(proofs/results/hosted-catalog.json) to the exact bytes of each template, of the reusable workflows it
calls and of the repository files its steps execute or read, and renders
docs/catalog-qualification.md.

    python proofs/catalog.py            # check; print a JSON report; exit 1 on any problem
    python proofs/catalog.py --check    # also fail if the rendered matrix is out of date
    python proofs/catalog.py --write    # rewrite docs/catalog-qualification.md

A hosted claim is PASS only when a receipt exists for the template's current bytes and
every observed job conclusion matches the registered expectation. A template whose bytes,
callees or executed files changed since its receipt is STALE; one with no receipt is NOT_RUN. Neither is a pass.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_workflows as cw  # noqa: E402

ROOT = HERE.parent
REGISTRY = ROOT / "workflows" / "catalog.json"
RECEIPT = ROOT / "proofs" / "results" / "hosted-catalog.json"
MATRIX = ROOT / "docs" / "catalog-qualification.md"
LINKED_DOCS = ("workflows/README.md", "docs/catalog-qualification.md", "docs/provider-portability.md")
KINDS = {"shape", "experiment"}
LINK = re.compile(r"\]\(([^)\s]+)\)")
PATH_TOKEN = re.compile(r"[A-Za-z0-9_./-]+")
PROOFS_MODULE = re.compile(r"\bproofs[./]([A-Za-z_][A-Za-z0-9_]*)")
DISCOVER = re.compile(r"-s\s+([A-Za-z0-9_./-]+)\s+-p\s+([A-Za-z0-9_.*?-]+)")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def blob(data: bytes) -> str:
    """Git blob id of these bytes, so a receipt names exactly the file it ran."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def triggers(doc):
    on = doc.get(True, doc.get("on"))
    if isinstance(on, str):
        return [on]
    return list(on or [])


def fixtures(doc):
    found = []
    for job in (doc.get("jobs") or {}).values():
        for step in job.get("steps", []) or []:
            for module, _ in cw.FIXTURE_CALL.findall(step.get("run", "") or ""):
                name = Path(module).stem
                if name not in found:
                    found.append(name)
    return found


def runners(doc):
    labels = []
    for job in (doc.get("jobs") or {}).values():
        if "uses" in job:
            continue
        runs_on = job.get("runs-on")
        matrix = (job.get("strategy") or {}).get("matrix") or {}
        ref = re.fullmatch(r"\$\{\{\s*matrix\.([\w-]+)\s*\}\}", str(runs_on))
        for label in (matrix.get(ref.group(1), []) if ref else [runs_on]):
            if label not in labels:
                labels.append(label)
    return labels


def gate_jobs(doc):
    return [name for name, job in (doc.get("jobs") or {}).items() if cw.job_condition(job.get("if"))[0]]


def expected_jobs(root, doc, prefix=""):
    """Every job name a hosted run of this workflow reports: one per matrix leg, and the callee's jobs
    under "caller / callee" for a local reusable call. Returns (names, problem)."""
    names = []
    for job_id, job in (doc.get("jobs") or {}).items():
        if "name" in job:
            return [], f"job {job_id!r} sets a display name, which the receipt check does not derive"
        uses = job.get("uses")
        if uses:
            local = re.fullmatch(r"\./\.github/workflows/([\w.-]+\.ya?ml)", str(uses))
            if not local or not (root / "workflows" / local.group(1)).is_file():
                return [], f"job {job_id!r} calls {uses!r}, which is not a catalog template"
            callee = cw.load_yaml().safe_load((root / "workflows" / local.group(1)).read_bytes())
            inner, problem = expected_jobs(root, callee, f"{prefix}{job_id} / ")
            if problem:
                return [], problem
            names += inner
            continue
        legs, problem = cw.matrix_assignments((job.get("strategy") or {}).get("matrix"))
        if problem:
            return [], f"job {job_id!r}: {problem}"
        for leg in legs:
            suffix = f" ({', '.join(str(v) for v in leg.values())})" if leg else ""
            names.append(f"{prefix}{job_id}{suffix}")
    return names, None


def local_callees(root, doc, seen=()):
    """Catalog templates this workflow calls as local reusable workflows, transitively."""
    found = []
    for job in (doc.get("jobs") or {}).values():
        local = re.fullmatch(r"\./\.github/workflows/([\w.-]+\.ya?ml)", str(job.get("uses", "")))
        if local and local.group(1) not in seen and local.group(1) not in found:
            path = root / "workflows" / local.group(1)
            if path.is_file():
                found.append(local.group(1))
                callee = cw.load_yaml().safe_load(path.read_bytes())
                found += [c for c in local_callees(root, callee, (*seen, *found)) if c not in found]
    return found


def proofs_files(root):
    return sorted(p for p in (root / "proofs").rglob("*") if p.is_file() and "__pycache__" not in p.parts)


def executed_inputs(root, doc):
    """Repository files a template's run steps execute or read, with what those files import or name.

    A run step names files directly (`python proofs/x.py`, `diff - proofs/results/y.csv`), by module
    (`from proofs.x import f`) or through `unittest discover -s DIR -p PATTERN`. From each Python file
    reached, every sibling module it imports and every proofs/ file whose name appears as a string literal
    is followed in turn. The set errs toward including too much: an extra file only makes a receipt STALE
    sooner.
    """
    def rel(path):
        return path.resolve().relative_to(root.resolve()).as_posix()

    found = set()
    for job in (doc.get("jobs") or {}).values():
        for step in job.get("steps", []) or []:
            text = step.get("run", "") or ""
            for token in PATH_TOKEN.findall(text):
                path = root / token
                if ".." not in Path(token).parts and path.is_file():
                    found.add(rel(path))
            for module in PROOFS_MODULE.findall(text):
                if (root / "proofs" / f"{module}.py").is_file():
                    found.add(f"proofs/{module}.py")
            for directory, pattern in DISCOVER.findall(text):
                if ".." not in Path(directory).parts and (root / directory).is_dir():
                    found.update(rel(p) for p in (root / directory).glob(pattern) if p.is_file())
    named = {}
    for path in proofs_files(root):
        for key in {path.name, path.relative_to(root / "proofs").as_posix(), rel(path)}:
            named.setdefault(key, set()).add(rel(path))
    queue = sorted(p for p in found if p.endswith(".py"))
    while queue:
        tree = ast.parse((root / queue.pop()).read_bytes())
        reached = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                modules = [node.module] + [f"{node.module}.{alias.name}" for alias in node.names]
            else:
                modules = []
            for module in modules:
                parts = module.split(".")
                name = parts[1] if parts[0] == "proofs" and len(parts) > 1 else parts[0]
                if (root / "proofs" / f"{name}.py").is_file():
                    reached.add(f"proofs/{name}.py")
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                reached.update(named.get(node.value, ()))
        for path in sorted(reached - found):
            found.add(path)
            if path.endswith(".py"):
                queue.append(path)
    return sorted(found)


def input_blobs(root, doc):
    """Blob of every executed input of a template and of the local reusable workflows it calls."""
    paths = set(executed_inputs(root, doc))
    for callee in local_callees(root, doc):
        paths.update(executed_inputs(root, cw.load_yaml().safe_load((root / "workflows" / callee).read_bytes())))
    return {path: blob((root / path).read_bytes()) for path in sorted(paths)}


def expected_conclusion(job, expect):
    """The registered conclusion for a reported job name; matrix legs take their job's expectation."""
    return expect.get(job, expect.get(job.split(" (", 1)[0], "success"))


def hosted_status(name, entry, data, doc, receipt, problems, root=ROOT):
    plan = entry["hosted"]
    if not plan.get("run"):
        return "NOT_RUN", plan.get("reason", "not run")
    record = (receipt or {}).get("templates", {}).get(name)
    if not record:
        return "NOT_RUN", "no hosted receipt"
    # a template run through a supplementary harness carries its own candidate and date
    candidate = (record.get("candidate") or receipt.get("candidate", ""))[:7]
    date = record.get("date") or receipt.get("date", "")
    if record.get("blob") != blob(data):
        return "STALE", f"template changed since the hosted run at {candidate}"
    for callee in local_callees(root, doc):
        ran = (receipt.get("templates", {}).get(callee) or {}).get("blob")
        if ran != blob((root / "workflows" / callee).read_bytes()):
            return "STALE", f"called template {callee} changed since the hosted run at {candidate}"
    ran = record.get("inputs")
    inputs = input_blobs(root, doc)
    for path, current in inputs.items():
        if ran is None or path not in ran:
            return "STALE", f"no hosted record of executed file {path}"
        if ran[path] != current:
            return "STALE", f"executed file {path} changed since the hosted run at {candidate}"
    for path in sorted(set(ran or {}) - set(inputs)):
        state = "is no longer reached" if (root / path).is_file() else "was removed"
        return "STALE", f"executed file {path} {state} since the hosted run at {candidate}"
    required, problem = expected_jobs(root, doc)
    if problem:
        problems.append(f"{name}: hosted receipt cannot be checked: {problem}")
        return "FAIL", "receipt cannot be checked"
    expect = plan.get("expect", {})
    runs = record.get("runs", [])
    if not runs:
        problems.append(f"{name}: hosted receipt lists no runs")
        return "FAIL", "receipt lists no runs"
    failed = False
    for index, run in enumerate(runs, 1):
        observed = run.get("jobs", {})
        if not observed:
            problems.append(f"{name}: hosted receipt lists no jobs for run {index}")
            failed = True
            continue
        missing = sorted(set(required) - set(observed))
        extra = sorted(set(observed) - set(required))
        wrong = {job: got for job, got in observed.items()
                 if job in required and got != expected_conclusion(job, expect)}
        if missing or extra or wrong:
            problems.append(f"{name}: hosted run {index} does not match the registered expectation:"
                            f" missing {missing}, unexpected {extra}, differing {wrong}")
            failed = True
    if failed:
        return "FAIL", "observed jobs or conclusions differ from expectation"
    shown = ", ".join(sorted({f"{job} {got}" for run in runs for job, got in run["jobs"].items() if got != "success"}))
    count = f"{len(runs)} runs, " if len(runs) > 1 else ""
    return "PASS", f"{count}{candidate}, {date}" + (f"; {shown} as expected" if shown else "")


def check_links(problems, root=ROOT):
    for rel in LINKED_DOCS:
        path = root / rel
        if not path.is_file():
            continue
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            if not (path.parent / target.split("#", 1)[0]).exists():
                problems.append(f"{rel}: broken link {target}")


def build(root=ROOT, registry_path=None, receipt_path=None):
    """Return (rows, problems, receipt) for the registry against the templates under root."""
    yaml = cw.load_yaml()
    require(yaml is not None, "PyYAML is required")
    registry = json.loads((registry_path or root / "workflows" / "catalog.json").read_text(encoding="utf-8"))
    receipt_file = receipt_path or root / "proofs" / "results" / "hosted-catalog.json"
    receipt = json.loads(receipt_file.read_text(encoding="utf-8")) if receipt_file.is_file() else None
    entries = registry.get("templates", {})
    files = sorted(p.name for p in (root / "workflows").glob("*.yml"))
    problems = [f"{name}: template has no registry entry" for name in files if name not in entries]
    problems += [f"{name}: registry entry has no template" for name in entries if name not in files]
    active = root / ".github" / "workflows"
    if active.is_dir():
        problems += [f".github/workflows/{p.name}: a catalog template is installed as an active workflow"
                     for p in sorted(active.iterdir()) if p.name in files]
    registered = registry.get("negative_controls", {})
    for name, spec in registered.items():
        expect = spec.get("expect") or {}
        if spec.get("source") not in files:
            problems.append(f"{name}: registered negative control names unknown template {spec.get('source')!r}")
        if not any(v == "failure" for v in expect.values()):
            problems.append(f"{name}: registered negative control expects no failing job, so nothing names the job that detects the defect")
    recorded = (receipt or {}).get("negative_controls") or {}
    if receipt is not None:
        problems += [f"{name}: registered negative control has no hosted run" for name in registered if name not in recorded]
    for name, control in recorded.items():
        if control.get("source") not in files:
            problems.append(f"{name}: negative control names unknown template {control.get('source')!r}")
        concluded = [run.get("conclusion") for run in control.get("runs", [])]
        if not concluded or any(c != "failure" for c in concluded):
            problems.append(f"{name}: negative control did not fail (concluded {concluded}), so the hosted run could not detect a planted defect")
        spec = registered.get(name)
        if spec is None:
            problems.append(f"{name}: negative control has no registered expectation, so its job conclusions are not checked")
            continue
        if control.get("source") != spec.get("source"):
            problems.append(f"{name}: receipt source {control.get('source')!r} differs from registered {spec.get('source')!r}")
        # The workflow conclusion alone does not show detection: a planted failing job fails the run even
        # when the gate wrongly passes, so every pre-registered job conclusion must appear in every run.
        for run in control.get("runs", []):
            jobs = run.get("jobs") or {}
            for job, want in sorted((spec.get("expect") or {}).items()):
                if jobs.get(job) != want:
                    problems.append(f"{name}: run {run.get('run_id', '?')} job {job!r} concluded {jobs.get(job)!r}, "
                                    f"expected {want!r}, so the receipt does not show the planted defect detected")
    rows = []
    for name in files:
        entry = entries.get(name)
        if entry is None:
            continue
        data = (root / "workflows" / name).read_bytes()
        doc = yaml.safe_load(data)
        jobs = list((doc.get("jobs") or {}).keys())
        for key in ("kind", "claim", "obligations", "effect", "platform_features", "related", "hosted"):
            if key not in entry:
                problems.append(f"{name}: registry entry lacks {key!r}")
        if entry.get("kind") not in KINDS:
            problems.append(f"{name}: kind {entry.get('kind')!r} is not one of {sorted(KINDS)}")
        if not str(entry.get("claim", "")).strip():
            problems.append(f"{name}: empty claim")
        for job in entry.get("obligations", []):
            if job not in jobs:
                problems.append(f"{name}: obligation {job!r} is not a job in the template")
        for other in entry.get("related", {}):
            if other not in files or other == name:
                problems.append(f"{name}: related template {other!r} does not exist")
        gates = gate_jobs(doc)
        if entry.get("obligations") and not gates and not any("needs" in j for j in doc["jobs"].values()):
            problems.append(f"{name}: obligations are declared but no job depends on them")
        found = fixtures(doc)
        calls = [job["uses"] for job in doc["jobs"].values() if "uses" in job]
        if not found and not calls and not entry.get("hosted", {}).get("run"):
            problems.append(f"{name}: no local fixture and no hosted run, so nothing tests the claim")
        concurrency = doc.get("concurrency") or {}
        if entry.get("effect") and concurrency.get("cancel-in-progress") not in (None, False):
            problems.append(f"{name}: effect-shaped template cancels in-progress runs")
        if not entry.get("effect") and any("environment" in j for j in doc["jobs"].values()):
            problems.append(f"{name}: a job binds an environment but the registry does not mark it as an effect")
        plan = entry.get("hosted", {})
        for job in plan.get("expect", {}):
            if job.split(" (")[0] not in jobs:
                problems.append(f"{name}: hosted expectation names unknown job {job!r}")
        if plan.get("run") is False and not plan.get("reason"):
            problems.append(f"{name}: hosted run excluded without a recorded reason")
        status, detail = hosted_status(name, entry, data, doc, receipt, problems, root)
        on = triggers(doc)
        rows.append(dict(
            file=name, kind=entry.get("kind"), claim=entry.get("claim"), triggers=on,
            automatic=sorted(set(on) & cw.AUTOMATIC), runners=runners(doc), gates=gates,
            obligations=entry.get("obligations", []), fixtures=found, calls=calls, effect=bool(entry.get("effect")),
            concurrency=concurrency, platform=entry.get("platform_features", []),
            related=entry.get("related", {}), hosted=status, hosted_detail=detail, blob=blob(data)))
    return rows, problems, receipt


def render(rows, receipt, registry=None):
    counts = {}
    for row in rows:
        counts[row["hosted"]] = counts.get(row["hosted"], 0) + 1
    out = [
        "# Workflow catalog qualification",
        "",
        "<!-- Generated by `python proofs/catalog.py --write` from workflows/catalog.json, the templates and "
        "proofs/results/hosted-catalog.json. Do not edit by hand. -->",
        "",
        "Every template in [the catalog](../workflows/README.md) with what it claims, what makes it start, "
        "where it runs, what its gate requires, and what evidence stands behind it. Local evidence comes from "
        "`python proofs/check_workflows.py` (static checks, executed fixtures and gate truth tables) and "
        "`python proofs/verify_local.py`. Hosted evidence is a receipt for a GitHub-hosted run of the template's "
        "exact bytes and of the repository files it executes; a template or executed file edited after the run "
        "is shown as STALE, not PASS. Provider differences are in "
        "[provider portability](provider-portability.md).",
        "",
    ]
    if receipt:
        harness = receipt.get("harness", {})
        out += [
            f"Hosted receipt: candidate `{receipt.get('candidate', '')[:12]}`, run {receipt.get('date', '')} on "
            f"standard GitHub-hosted runners through harness PR #{harness.get('pr', '?')} "
            f"(`{str(harness.get('commit', ''))[:12]}`). {harness.get('transformation', '')}",
            "",
        ]
        for extra in receipt.get("supplementary_harnesses", []):
            names = ", ".join(f"`{name}`" for name in extra.get("templates", []))
            out += [
                f"Supplementary harness PR #{extra.get('pr', '?')} (`{str(extra.get('commit', ''))[:12]}`) ran {names} "
                f"at candidate `{str(extra.get('candidate', ''))[:12]}`, pre-registered in "
                f"{extra.get('preregistration', 'an unrecorded place')}; {extra.get('runs_total', '?')} run, "
                f"{extra.get('reruns', '?')} reruns.",
                "",
            ]
    else:
        out += ["No hosted receipt is recorded yet; every hosted claim is NOT_RUN.", ""]
    controls = (receipt or {}).get("negative_controls") or {}
    if controls:
        out += ["Negative controls in the same hosted run, each planting one defect in a copy of a template. "
                "The pre-registered job conclusions are checked against every recorded run:", ""]
        for name, control in sorted(controls.items()):
            spec = (registry or {}).get("negative_controls", {}).get(name, {})
            jobs = ", ".join(f"{job} {got}" for run in control.get("runs", []) for job, got in sorted(run.get("jobs", {}).items()))
            expect = ", ".join(f"{job} {want}" for job, want in sorted((spec.get("expect") or {}).items())) or "none registered"
            planted = f" planted defect: {spec['defect']};" if spec.get("defect") else ""
            out.append(f"- `{name}` (from {control.get('source')}):{planted} expected {expect}; observed {jobs}.")
        out.append("")
    out += ["Hosted status: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".", ""]
    out += [
        "| Template | Kind | Claim | Starts on | Runners | Gate requires | Local fixtures | Hosted | Not covered |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        starts = ", ".join(f"**{t}**" if t in r["automatic"] else t for t in r["triggers"])
        gate = ", ".join(r["obligations"]) if r["obligations"] else "none"
        if r["gates"]:
            gate += f" (gate `{', '.join(r['gates'])}`, truth table checked)"
        hosted = f"{r['hosted']}: {r['hosted_detail']}"
        extra = list(r["platform"])
        if r["effect"]:
            extra.append("effect-shaped: " + ("serialized, no cancellation" if r["concurrency"] else "not serialized"))
        out.append("| " + " | ".join([
            f"[{r['file']}](../workflows/{r['file']})", r["kind"], r["claim"], starts,
            ", ".join(map(str, r["runners"])) or "caller's", gate,
            ", ".join(f"`{f}`" for f in r["fixtures"])
            or ("through " + ", ".join(Path(c).name for c in r["calls"]) if r["calls"]
                else "none; inline steps, tested by the hosted run"), hosted,
            "; ".join(extra) or "none"]) + " |")
    out += [
        "",
        "Triggers in **bold** start the workflow by themselves once it is installed in `.github/workflows/`.",
        "",
        "## Related templates",
        "",
        "Earlier templates are short teaching shapes; later ones are experiments that test the same idea "
        "against an oracle. None is a duplicate: each pair below keeps a distinct teaching or detection value, "
        "so nothing was consolidated. Removing a template would also change manuscript references, which "
        "belong to the manuscript workstream.",
        "",
    ]
    for r in rows:
        for other, why in r["related"].items():
            out.append(f"- [{r['file']}](../workflows/{r['file']}) and [{other}](../workflows/{other}): {other[:2]} {why}.")
    out += [
        "",
        "## What a status means",
        "",
        "- **PASS**: a hosted run of these exact template bytes concluded every job as registered "
        "(success unless the registry expects otherwise, such as a route that skips a job).",
        "- **STALE**: the template, a reusable workflow it calls, or a repository file its steps execute or "
        "read changed after its hosted run; the old receipt no longer describes what would run now.",
        "- **NOT_RUN**: no hosted run of this template, with the reason. The local evidence still applies.",
        "- A hosted PASS shows the template runs on GitHub's runners on that date. It does not qualify branch "
        "protection, required-check settings, `merge_group` or `schedule` behaviour, concurrency cancellation, "
        "or the template as installed in another repository with its own settings.",
        "",
    ]
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if the rendered matrix is out of date")
    parser.add_argument("--write", action="store_true", help="rewrite docs/catalog-qualification.md")
    args = parser.parse_args(argv)
    if cw.load_yaml() is None:
        print(json.dumps({"status": "NOT_RUN", "reason": "PyYAML is not installed"}))
        return 2
    rows, problems, receipt = build()
    registry = json.loads((ROOT / "workflows" / "catalog.json").read_text(encoding="utf-8"))
    text = render(rows, receipt, registry) + "\n"
    if args.write:
        MATRIX.write_text(text, encoding="utf-8")
    check_links(problems)
    if args.check and (not MATRIX.is_file() or MATRIX.read_text(encoding="utf-8") != text):
        problems.append("docs/catalog-qualification.md is out of date; run python proofs/catalog.py --write")
    summary = {}
    for row in rows:
        summary[row["hosted"]] = summary.get(row["hosted"], 0) + 1
    report = dict(templates=len(rows), hosted=summary, problems=problems,
                  rows=[{k: r[k] for k in ("file", "kind", "hosted", "hosted_detail", "blob")} for r in rows])
    print(json.dumps(report, indent=2))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
