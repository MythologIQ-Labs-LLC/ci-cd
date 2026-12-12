"""Static and local-fixture checks for the inactive workflow templates.

Run from the repository root: ``python proofs/check_workflows.py``.
Requires PyYAML for parsing; without it the check reports NOT_RUN and exits 2.
This is local static qualification. It does not execute GitHub Actions, contact
a provider or establish hosted runner, action or platform semantics.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = "# Reference template; inactive until copied into .github/workflows/."
AUTOMATIC = {"push", "pull_request", "pull_request_target", "merge_group", "schedule", "workflow_run",
             "issues", "issue_comment", "release", "repository_dispatch"}
FORBIDDEN_EVENTS = {"pull_request_target", "workflow_run"}
PIN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[^@]+)?@[0-9a-f]{40}$")
EXPR = re.compile(r"\$\{\{\s*(.*?)\s*\}\}")
PROOF_CALL = re.compile(r"python\s+(proofs/[A-Za-z0-9_]+\.py)(?:\s+(\"?\$?[A-Za-z_]+\"?))?")
RESULTS = ("success", "failure", "cancelled", "skipped", "")
NEEDS_OUTPUT = re.compile(r"\$\{\{\s*needs\.([\w-]+)\.outputs\.([\w-]+)\s*\}\}")
STEP_OUTPUT = re.compile(r"\$\{\{\s*steps\.([\w-]+)\.outputs\.([\w-]+)\s*\}\}")
CAPTURE = re.compile(r"(\w+)=\$\(python\s+(proofs/[A-Za-z0-9_]+\.py)(?:\s+(\"?\$?[A-Za-z_]+\"?))?\)")
WRITE_OUTPUT = re.compile(r"printf\s+'([\w-]+)=%s\\n'\s+\"\$(\w+)\"\s+>>\s+\"\$GITHUB_OUTPUT\"")


def output_writes(script, module, arg):
    """Step outputs that a script sets from this fixture call: ``v=$(python m a)`` then
    ``printf 'k=%s\\n' "$v" >> "$GITHUB_OUTPUT"``. Returns the output names."""
    variables = {var for var, mod, a in CAPTURE.findall(script) if mod == module and a.strip('"') == arg}
    return [key for key, var in WRITE_OUTPUT.findall(script) if var in variables]


CALLER = "<caller-supplied>"


def arg_values(arg, step, job, doc, matrix, supplied):
    """Values a fixture argument takes, resolved through the declared environment.

    A shell variable is looked up in the step, job and workflow ``env`` mappings in that
    order. Its value may be a literal, ``${{ matrix.<key> }}`` (one value per matrix entry)
    or ``${{ inputs.<key> }}`` (the caller's ``with`` value, or CALLER when checked alone).
    Returns (values, problem); problem is set when the binding cannot be resolved."""
    if not arg.startswith("$"):
        return ([arg] if arg else [""]), None
    var = arg[1:]
    for scope in (step, job, doc):
        env = scope.get("env") or {}
        if var in env:
            raw = "" if env[var] is None else str(env[var])
            break
    else:
        return [], f"unbound shell variable ${var}"
    ref = re.fullmatch(r"\$\{\{\s*(matrix|inputs)\.([\w-]+)\s*\}\}", raw)
    if ref and ref.group(1) == "matrix":
        if ref.group(2) not in matrix:
            return [], f"${var} names matrix.{ref.group(2)}, which the matrix does not define"
        return [str(v) for v in matrix[ref.group(2)]], None
    if ref:
        if supplied is None:
            return [CALLER], None
        if ref.group(2) not in supplied:
            return [], f"${var} names inputs.{ref.group(2)}, which the caller does not supply"
        return [str(supplied[ref.group(2)])], None
    if "${{" in raw:
        return [], f"${var} is bound to an expression this checker cannot resolve: {raw!r}"
    return [raw], None


def resolve_job_outputs(job, step_outputs):
    """A job's declared outputs as GitHub would evaluate them, or None where this
    checker cannot tell (an expression other than a plain step-output reference)."""
    resolved = {}
    for key, raw in (job.get("outputs") or {}).items():
        raw = "" if raw is None else str(raw)
        ref = STEP_OUTPUT.fullmatch(raw)
        if ref:
            resolved[key] = step_outputs.get(ref.group(1), {}).get(ref.group(2))
        else:
            resolved[key] = None if "${{" in raw else raw
    return resolved


def load_yaml():
    try:
        import yaml
    except ImportError:
        return None
    return yaml


def pattern_names():
    sys.path.insert(0, str(ROOT / "proofs"))
    try:
        import patterns
        return set(patterns.NAMES)
    finally:
        sys.path.pop(0)


def triggers(doc):
    # PyYAML (YAML 1.1) reads the bare key ``on`` as boolean True.
    on = doc.get("on", doc.get(True))
    if isinstance(on, str):
        return {on: None}
    if isinstance(on, list):
        return {name: None for name in on}
    return dict(on or {})


def walk_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from walk_strings(k)
            yield from walk_strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from walk_strings(v)


def needs_of(job):
    needs = job.get("needs", [])
    return [needs] if isinstance(needs, str) else list(needs)


def acyclic(jobs):
    state = {}

    def visit(name):
        if state.get(name) == 1:
            return False
        if state.get(name) == 2:
            return True
        state[name] = 1
        ok = all(visit(n) for n in needs_of(jobs[name]) if n in jobs)
        state[name] = 2
        return ok
    return all(visit(name) for name in jobs)


def check_expression(expr, job_name, job, jobs, inputs):
    """Return a problem string or None for one expression body."""
    if expr in ("always()",) or expr.startswith("github."):
        return None
    m = re.fullmatch(r"needs\.([\w-]+)\.(result|outputs\.([\w-]+))(\s*==\s*'[\w-]+')?", expr)
    if m:
        target, _, output, _ = m.groups()
        if target not in needs_of(job):
            return f"{expr}: job {target!r} is not in needs of {job_name!r}"
        if output and output not in (jobs.get(target, {}).get("outputs") or {}):
            return f"{expr}: job {target!r} declares no output {output!r}"
        return None
    m = re.fullmatch(r"steps\.([\w-]+)\.outputs\.([\w-]+)", expr)
    if m:
        ids = {s.get("id") for s in job.get("steps", [])}
        return None if m.group(1) in ids else f"{expr}: no step id {m.group(1)!r} in {job_name!r}"
    m = re.fullmatch(r"matrix\.([\w-]+)", expr)
    if m:
        matrix = (job.get("strategy") or {}).get("matrix") or {}
        return None if m.group(1) in matrix else f"{expr}: matrix has no key {m.group(1)!r}"
    m = re.fullmatch(r"inputs\.([\w-]+)", expr)
    if m:
        return None if m.group(1) in inputs else f"{expr}: workflow_call declares no input {m.group(1)!r}"
    return f"{expr}: expression outside the checked subset"


def gate_truth_table(job, jobs, problems):
    """Execute a gate's shell script over every upstream result combination."""
    bash = shutil.which("bash")
    if not bash:
        return "NOT_RUN: bash unavailable"
    needs = needs_of(job)
    conditional = {n for n in needs if "if" in jobs.get(n, {})}
    for step in job.get("steps", []):
        script, env = step.get("run"), step.get("env") or {}
        if not script:
            continue
        variables = {}
        for key, value in env.items():
            m = EXPR.fullmatch(str(value))
            if not m:
                continue
            ref = re.fullmatch(r"needs\.([\w-]+)\.(result|outputs\.([\w-]+))", m.group(1))
            if ref:
                variables[key] = (ref.group(1), ref.group(3))
        domains = []
        for key, (target, output) in variables.items():
            domains.append([(key, v) for v in (("docs", "full", "", "other") if output else RESULTS)])
        admitted = []
        for combo in itertools.product(*domains):
            run_env = {**os.environ, **dict(combo)}
            code = subprocess.run([bash, "-e", "-c", script], env=run_env, capture_output=True).returncode
            if code == 0:
                admitted.append(dict(combo))
        result_keys = {k: t for k, (t, o) in variables.items() if o is None}
        missing = set(needs) - set(result_keys.values())
        if missing:
            problems.append(f"gate does not inspect results of {sorted(missing)}")
        if not admitted:
            problems.append("gate admits no combination of upstream results")
        for row in admitted:
            for key, target in result_keys.items():
                value = row[key]
                if value in ("failure", "cancelled", ""):
                    problems.append(f"gate admits {target}={value!r}: {row}")
                elif value == "skipped" and target not in conditional:
                    problems.append(f"gate admits skipped unconditional job {target!r}: {row}")
        return f"{len(admitted)} admitting of {len(list(itertools.product(*domains)))} combinations"
    return "no gate script"


def check_file(path, yaml, names, documented, execute, supplied=None, callers=()):
    """Check one template. ``supplied`` holds a caller's ``with`` inputs when this file is
    checked as a reusable workflow on behalf of ``callers``."""
    problems, notes, job_outputs = [], {}, {}
    text = path.read_text(encoding="utf-8")
    if ".github/workflows" in path.resolve().as_posix():
        problems.append("template is located under an active .github/workflows directory")
    if not text.startswith(HEADER):
        problems.append("missing inactive-template header")
    try:
        doc = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        return dict(file=path.name, problems=[f"YAML parse error: {exc.__class__.__name__}"], notes=notes)
    if not isinstance(doc, dict) or not isinstance(doc.get("jobs"), dict) or not doc.get("name"):
        return dict(file=path.name, problems=["not a workflow mapping with name and jobs"], notes=notes)
    events = triggers(doc)
    notes["triggers"] = sorted(events)
    notes["automatic_triggers"] = sorted(set(events) & AUTOMATIC)
    if not events:
        problems.append("no trigger")
    for event in sorted(set(events) & FORBIDDEN_EVENTS):
        problems.append(f"privileged trigger {event}")
    if doc.get("permissions") != {"contents": "read"}:
        problems.append(f"top-level permissions {doc.get('permissions')!r} != contents: read")
    inputs = ((events.get("workflow_call") or {}).get("inputs")) or {}
    jobs = doc["jobs"]
    for s in walk_strings(doc):
        if "secrets." in s or s == "inherit":
            problems.append(f"secret reference {s!r}")
    if not acyclic(jobs):
        problems.append("job dependency cycle")
    pins = set()
    for name, job in jobs.items():
        if not isinstance(job, dict):
            problems.append(f"job {name!r} is not a mapping")
            continue
        if "permissions" in job and any(v != "read" for v in dict(job["permissions"]).values()):
            problems.append(f"job {name!r} elevates permissions")
        for need in needs_of(job):
            if need not in jobs:
                problems.append(f"job {name!r} needs unknown job {need!r}")
        if "uses" in job:
            pattern = (job.get("with") or {}).get("pattern")
            if pattern is not None and pattern not in names:
                problems.append(f"unknown pattern {pattern!r} passed to reusable workflow")
            target = job["uses"]
            local = target.startswith("./.github/workflows/")
            callee = path.parent / Path(target).name
            if not local or not callee.exists():
                problems.append(f"job {name!r} calls unresolved reusable workflow {target!r}")
            elif callee.resolve() in callers or callee.resolve() == path.resolve():
                problems.append(f"job {name!r} calls a reusable workflow recursively")
            elif execute:
                # Run the callee's fixtures with this job's inputs, as GitHub would.
                sub_report = check_file(callee, yaml, names, documented, execute,
                                        supplied=dict(job.get("with") or {}),
                                        callers=callers + (path.resolve(),))
                notes.setdefault("fixture_runs", []).extend(
                    f"{callee.name}: {run}" for run in sub_report["notes"].get("fixture_runs", []))
                problems.extend(f"{callee.name} via {name!r}: {p}" for p in sub_report["problems"]
                                if any(k in p for k in ("fixture", "output transport", "binding", "unknown pattern")))
        else:
            if "runs-on" not in job:
                problems.append(f"job {name!r} has no runs-on")
            if "timeout-minutes" not in job:
                problems.append(f"job {name!r} has no timeout-minutes")
        for s in walk_strings({k: v for k, v in job.items() if k != "steps"}):
            for expr in EXPR.findall(s):
                p = check_expression(expr, name, job, jobs, inputs)
                if p:
                    problems.append(p)
        matrix = (job.get("strategy") or {}).get("matrix") or {}
        step_outputs = {}
        for step in job.get("steps", []) or []:
            uses = step.get("uses")
            if uses:
                if not PIN.match(uses):
                    problems.append(f"unpinned action {uses!r}")
                pins.add(uses)
                if uses.startswith("actions/checkout@") and (step.get("with") or {}).get("persist-credentials") is not False:
                    problems.append(f"checkout in {name!r} persists credentials")
            for s in walk_strings(step.get("env") or {}):
                for expr in EXPR.findall(s):
                    p = check_expression(expr, name, job, jobs, inputs)
                    if p:
                        problems.append(p)
            script = step.get("run")
            if not script:
                continue
            if "${{" in script:
                problems.append(f"expression interpolated directly into a run script in {name!r}")
            if shutil.which("bash"):
                syntax = subprocess.run(["bash", "-n", "-c", script], capture_output=True, text=True)
                if syntax.returncode:
                    problems.append(f"shell syntax error in {name!r}: {syntax.stderr.strip()}")
            for module, arg in PROOF_CALL.findall(script):
                if not (ROOT / module).is_file():
                    problems.append(f"missing fixture {module}")
                    continue
                arg = arg.strip('"')
                values, unbound = arg_values(arg, step, job, doc, matrix, supplied)
                if unbound:
                    problems.append(f"argument binding NOT_RUN for {module} in {name!r}: {unbound}")
                    continue
                if module == "proofs/patterns.py":
                    for value in values:
                        if value not in names and value != CALLER:
                            problems.append(f"unknown pattern {value!r}")
                if execute:
                    for value in values:
                        if value == CALLER:
                            notes.setdefault("fixture_not_run", []).append(
                                f"{module} {arg}: input is supplied by a caller; executed only through callers")
                            continue
                        cmd = [sys.executable, module] + ([value] if value else [])
                        # Supply upstream job outputs through the declared mapping: the fixture's
                        # stdout, the step output its script writes, then the job's outputs entry.
                        env, unresolved = dict(os.environ), []
                        for key, raw in (step.get("env") or {}).items():
                            ref = NEEDS_OUTPUT.fullmatch(str(raw))
                            if not ref:
                                continue
                            producer, output = ref.groups()
                            if output not in ((jobs.get(producer) or {}).get("outputs") or {}):
                                env[key] = ""  # GitHub evaluates an undeclared output as empty
                                continue
                            carried = job_outputs.get(producer, {}).get(output)
                            if carried is None:
                                unresolved.append(f"needs.{producer}.outputs.{output}")
                            else:
                                env[key] = carried
                        if unresolved:
                            problems.append(f"output transport NOT_RUN for {' '.join(cmd[1:])}: "
                                            f"cannot resolve {', '.join(unresolved)}")
                            continue
                        proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)
                        rc = proc.returncode
                        notes.setdefault("fixture_runs", []).append(f"{' '.join(cmd[1:])} -> {rc}")
                        if rc:
                            problems.append(f"fixture command failed: {' '.join(cmd[1:])}")
                        elif step.get("id"):
                            out = proc.stdout.rstrip("\n")  # $(...) strips trailing newlines only
                            for key in output_writes(script, module, arg):
                                if "\n" in out:
                                    problems.append(f"multi-line value for step output {key!r} in {name!r}")
                                step_outputs.setdefault(step["id"], {})[key] = out
        if "uses" not in job:
            job_outputs[name] = resolve_job_outputs(job, step_outputs)
        if job.get("if") == "${{ always() }}":
            notes.setdefault("gates", {})[name] = gate_truth_table(job, jobs, problems)
    notes["action_pins"] = sorted(pins)
    if path.name not in documented:
        problems.append("not listed in workflows/README.md")
    return dict(file=path.name, problems=problems, notes=notes)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="template files (default: workflows/*.yml)")
    parser.add_argument("--no-execute", action="store_true", help="skip local fixture command execution")
    args = parser.parse_args(argv)
    yaml = load_yaml()
    if yaml is None:
        print(json.dumps({"status": "NOT_RUN", "reason": "PyYAML is not installed"}))
        return 2
    paths = [Path(p) for p in args.paths] or sorted((ROOT / "workflows").glob("*.yml"))
    readme = (ROOT / "workflows" / "README.md").read_text(encoding="utf-8")
    documented = set(re.findall(r"\[([0-9]{2}-[\w-]+\.yml)\]\(", readme))
    names = pattern_names()
    reports = [check_file(p, yaml, names, documented, not args.no_execute) for p in paths]
    listed_missing = sorted(f for f in documented if not (ROOT / "workflows" / f).exists()) if not args.paths else []
    active = ROOT / ".github" / "workflows"
    summary = dict(
        scope="local static and fixture checks; hosted GitHub Actions semantics NOT_RUN",
        templates=len(reports),
        failing=[r["file"] for r in reports if r["problems"]],
        readme_rows_without_file=listed_missing,
        active_workflow_directory=active.is_dir() and any(active.iterdir()),
        reports=reports,
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 1 if summary["failing"] or listed_missing or summary["active_workflow_directory"] else 0


if __name__ == "__main__":
    sys.exit(main())
