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
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = "# Reference template; inactive until copied into .github/workflows/."
AUTOMATIC = {"push", "pull_request", "pull_request_target", "merge_group", "schedule", "workflow_run",
             "issues", "issue_comment", "release", "repository_dispatch"}
FORBIDDEN_EVENTS = {"pull_request_target", "workflow_run"}
PIN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[^@]+)?@[0-9a-f]{40}$")
EXPR = re.compile(r"\$\{\{\s*(.*?)\s*\}\}")
# A fixture call and the rest of its simple command, up to a shell operator or line end.
FIXTURE_CALL = re.compile(r"\bpython\s+(proofs/[A-Za-z0-9_]+\.py)([^\n|;&)]*)")
LITERAL_TOKEN = re.compile(r"[A-Za-z0-9_.:=/-]+")
VARIABLE_TOKEN = re.compile(r'"?\$([A-Za-z_]\w*)"?')
RESULTS = ("success", "failure", "cancelled", "skipped", "")
NEEDS_OUTPUT = re.compile(r"\$\{\{\s*needs\.([\w-]+)\.outputs\.([\w-]+)\s*\}\}")
STEP_OUTPUT = re.compile(r"\$\{\{\s*steps\.([\w-]+)\.outputs\.([\w-]+)\s*\}\}")
CALLER = "<caller-supplied>"
OUTPUT_CONDITION = re.compile(r"\$\{\{\s*needs\.([\w-]+)\.outputs\.([\w-]+)\s*(==|!=)\s*'([\w-]+)'\s*\}\}")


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


def fixture_calls(script):
    """Each ``python proofs/<m>.py`` call in a script with its whole argument list.

    Returns (calls, unsupported): calls are (module, tokens); a call whose arguments are not
    plain literals or ``$VAR`` references is reported instead of being guessed at."""
    calls, unsupported = [], []
    for module, rest in FIXTURE_CALL.findall(script):
        try:
            tokens = shlex.split(rest, posix=False)
        except ValueError:
            tokens = None
        if tokens is None or not all(LITERAL_TOKEN.fullmatch(t) or VARIABLE_TOKEN.fullmatch(t) for t in tokens):
            unsupported.append(f"python {module}{rest}".strip())
            continue
        calls.append((module, tokens))
    return calls, unsupported


def parse_github_output(text):
    """Parse a $GITHUB_OUTPUT file: ``name=value`` lines and ``name<<DELIM`` blocks."""
    values, lines, i = {}, text.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line:
            continue
        if "<<" in line and ("=" not in line or line.index("<<") < line.index("=")):
            key, delim = line.split("<<", 1)
            body = []
            while i < len(lines) and lines[i] != delim:
                body.append(lines[i])
                i += 1
            if i == len(lines):
                raise ValueError(f"unterminated {key}<<{delim}")
            i += 1
            values[key] = "\n".join(body)
        elif "=" in line:
            key, value = line.split("=", 1)
            values[key] = value
        else:
            raise ValueError(f"malformed line {line!r}")
    return values


def step_environments(step, job, doc, matrix, supplied, jobs, job_outputs):
    """Every environment a step runs with, resolved as GitHub would evaluate its ``env``.

    Returns (environments, problem, caller): caller is True when a value comes from a
    workflow_call input and the file is checked without a caller."""
    merged = {**(doc.get("env") or {}), **(job.get("env") or {}), **(step.get("env") or {})}
    assignments, problem = matrix_assignments(matrix)
    if problem:
        return [], problem, False
    environments, caller = [], False
    for assignment in assignments:
        env, problem, needs_caller = resolve_env(merged, assignment, supplied, jobs, job_outputs)
        if problem:
            return [], problem, False
        caller = caller or needs_caller
        environments.append(env)
    return environments, None, caller


def matrix_assignments(matrix):
    """One assignment per matrix job: the Cartesian product of the matrix's list keys.
    ``include``/``exclude`` and non-list values are reported rather than approximated."""
    if not matrix:
        return [{}], None
    if any(k in matrix for k in ("include", "exclude")) or not all(isinstance(v, list) for v in matrix.values()):
        return [], "matrix NOT_RUN: include, exclude or a non-list value is outside the checked subset"
    keys = list(matrix)
    return [dict(zip(keys, values)) for values in itertools.product(*(matrix[k] for k in keys))], None


def resolve_env(merged, assignment, supplied, jobs, job_outputs):
    """Resolve one environment for one matrix assignment. Returns (env, problem, caller)."""
    env, caller = {}, False
    for key, raw in merged.items():
        raw = "" if raw is None else str(raw)
        if "${{" not in raw:
            env[key] = raw
            continue
        ref = re.fullmatch(r"\$\{\{\s*(matrix|inputs)\.([\w-]+)\s*\}\}", raw)
        out = NEEDS_OUTPUT.fullmatch(raw)
        if ref and ref.group(1) == "matrix":
            if ref.group(2) not in assignment:
                return {}, f"argument binding NOT_RUN: {key} names undefined matrix.{ref.group(2)}", False
            env[key] = str(assignment[ref.group(2)])
        elif ref:
            if supplied is None:
                caller = True
                env[key] = CALLER
            elif ref.group(2) not in supplied:
                return {}, f"argument binding NOT_RUN: {key} names inputs.{ref.group(2)}, which the caller does not supply", False
            else:
                env[key] = str(supplied[ref.group(2)])
        elif out:
            producer, output = out.groups()
            if output not in ((jobs.get(producer) or {}).get("outputs") or {}):
                env[key] = ""  # GitHub evaluates an undeclared output as empty
                continue
            carried = job_outputs.get(producer, {}).get(output)
            if carried is None:
                return {}, f"output transport NOT_RUN: cannot resolve needs.{producer}.outputs.{output}", False
            env[key] = carried
        else:
            return {}, f"env binding NOT_RUN: {key} is bound to {raw!r}, which this checker cannot evaluate", False
    return env, None, caller


def describe_calls(calls, env):
    """The fixture commands a run executes, with $VAR arguments shown at their values."""
    parts = []
    for module, tokens in calls:
        shown = []
        for t in tokens:
            var = VARIABLE_TOKEN.fullmatch(t)
            shown.append(env[var.group(1)] if var and var.group(1) in env else t)
        parts.append(" ".join([module] + shown))
    return "; ".join(parts)


def run_step(script, env):
    """Run a step script as GitHub's default bash shell would, from the repository root,
    with ``python`` on PATH bound to this interpreter and its optimization level, so a check
    run under ``-O`` runs its fixtures under ``-O`` too. Returns (exit status, outputs text)."""
    with tempfile.TemporaryDirectory() as tmp:
        shim = Path(tmp) / "bin"
        shim.mkdir()
        launcher = shim / "python"
        flags = " -" + "O" * sys.flags.optimize if sys.flags.optimize else ""
        launcher.write_text(f'#!/bin/sh\nexec {shlex.quote(sys.executable)}{flags} "$@"\n', encoding="utf-8")
        launcher.chmod(0o755)
        output = Path(tmp) / "github_output"
        output.touch()
        run_env = {**os.environ, **env, "PATH": f"{shim}{os.pathsep}{os.environ.get('PATH', '')}",
                   "GITHUB_OUTPUT": str(output)}
        proc = subprocess.run(["bash", "--noprofile", "--norc", "-eo", "pipefail", "-c", script],
                              cwd=ROOT, env=run_env, capture_output=True, text=True, timeout=300)
        return proc.returncode, output.read_text(encoding="utf-8")


def run_context(step, job, doc):
    """Why a run step's declared context differs from the one ``run_step`` uses (the
    repository root and GitHub's default bash), or None. The step's own setting wins over
    the job's ``defaults.run``, which wins over the workflow's."""
    for key in ("working-directory", "shell"):
        for where, source in (("step", step), ("job", (job.get("defaults") or {}).get("run") or {}),
                              ("workflow", (doc.get("defaults") or {}).get("run") or {})):
            value = source.get(key) if isinstance(source, dict) else None
            if value is None:
                continue
            value = str(value).strip()
            if key == "working-directory" and value in (".", "./"):
                break
            if key == "shell" and value == "bash":
                break
            return f"{where} sets {key}: {value!r}"
    return None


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
    m = re.fullmatch(r"needs\.([\w-]+)\.(result|outputs\.([\w-]+))(\s*[!=]=\s*'[\w-]+')?", expr)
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


STATUS_CALL = re.compile(r"\b(always|success|failure|cancelled)\s*\(")


def job_condition(raw):
    """Classify a job's ``if``. Returns (is_gate, problem).

    ``always()`` is a gate however it is spelled (with or without ``${{ }}``, any spacing).
    Any other status function, or a condition written without ``${{ }}``, is outside the
    checked subset and reported rather than treated as an ordinary dependent job."""
    if raw is None:
        return False, None
    text = str(raw).strip()
    wrapped = re.fullmatch(r"\$\{\{(.*)\}\}", text, re.S)
    body = re.sub(r"\s+", "", wrapped.group(1) if wrapped else text)
    if body == "always()":
        return True, None
    if STATUS_CALL.search(body):
        return False, f"job condition {raw!r} uses a status function other than always() (NOT_RUN)"
    if not wrapped:
        return False, f"job condition {raw!r} is not written as ${{{{ ... }}}}, so it is not checked (NOT_RUN)"
    return False, None


def gate_truth_table(job, jobs, problems, doc):
    """Execute a gate's whole step sequence over every combination of upstream values.

    Each distinct ``needs.<job>.result`` or ``needs.<job>.outputs.<name>`` reference is one
    dimension; a combination is admitted only when every run step exits 0 in order."""
    bash = shutil.which("bash")
    if not bash:
        return "NOT_RUN: bash unavailable"
    needs = needs_of(job)
    conditional = {n for n in needs if "if" in jobs.get(n, {})}
    steps = [step for step in job.get("steps", []) or [] if step.get("run")]
    if not steps:
        problems.append("gate job has no run step, so nothing checks its upstream results (NOT_RUN)")
        return "NOT_RUN: no gate script"
    for step in steps:
        context = run_context(step, job, doc)
        if context:
            problems.append(f"gate step {step.get('name') or step['run'][:40]!r}: {context}, which the truth table "
                            "does not reproduce (it runs from the repository root with bash); NOT_RUN")
            return "NOT_RUN: gate run context"
    if "continue-on-error" in job:
        problems.append("gate job sets continue-on-error; its result no longer reflects its steps (NOT_RUN)")
        return "NOT_RUN: job continue-on-error"
    for step in job.get("steps", []) or []:
        if "if" in step:
            problems.append(f"gate step {step.get('name') or step.get('run', '')[:40]!r} has an if condition, "
                            "which the truth table does not evaluate (NOT_RUN)")
            return "NOT_RUN: conditional gate step"
    for step in steps:
        if step.get("continue-on-error", False) not in (True, False):
            problems.append(f"gate step continue-on-error {step['continue-on-error']!r} is outside the checked subset (NOT_RUN)")
            return "NOT_RUN: step continue-on-error expression"
    refs, bindings = [], []
    for step in steps:
        if FIXTURE_CALL.search(step["run"]):
            problems.append("gate step calls a fixture; the truth table does not execute fixtures (NOT_RUN)")
            return "NOT_RUN: fixture call in gate"
        binding = {}
        for key, value in {**(doc.get("env") or {}), **(job.get("env") or {}), **(step.get("env") or {})}.items():
            value = "" if value is None else str(value)
            m = EXPR.fullmatch(value)
            if not m:
                binding[key] = ("literal", value)
                continue
            ref = re.fullmatch(r"needs\.([\w-]+)\.(result|outputs\.([\w-]+))", m.group(1))
            if not ref:
                problems.append(f"gate env {key} is bound to {value!r}, which the truth table cannot evaluate (NOT_RUN)")
                return "NOT_RUN: unsupported gate binding"
            target = (ref.group(1), ref.group(3))
            if target not in refs:
                refs.append(target)
            binding[key] = ("ref", target)
        bindings.append(binding)
    domains = [[(r, v) for v in (("docs", "full", "", "other") if r[1] else RESULTS)] for r in refs]
    admitted, total = [], 0
    for combo in itertools.product(*domains):
        total += 1
        values = dict(combo)
        for step, binding in zip(steps, bindings):
            env = {**os.environ, **{k: (x if kind == "literal" else values[x]) for k, (kind, x) in binding.items()}}
            code = subprocess.run([bash, "--noprofile", "--norc", "-eo", "pipefail", "-c", step["run"]],
                                  env=env, capture_output=True).returncode
            if code and step.get("continue-on-error") is not True:  # a tolerated failure does not stop the job
                break
        else:
            admitted.append(values)
    inspected = {target for target, output in refs if output is None}
    missing = set(needs) - inspected
    if missing:
        problems.append(f"gate does not inspect results of {sorted(missing)}")
    if not admitted:
        problems.append("gate admits no combination of upstream results")

    def shown(row):
        return {(f"{t}.outputs.{o}" if o else t): v for (t, o), v in row.items()}
    for row in admitted:
        for (target, output), value in row.items():
            if output is not None:
                continue
            if value in ("failure", "cancelled", ""):
                problems.append(f"gate admits {target}={value!r}: {shown(row)}")
            elif value == "skipped" and target not in conditional:
                problems.append(f"gate admits skipped unconditional job {target!r}: {shown(row)}")
    return f"{len(admitted)} admitting of {total} combinations"


def dependency_order(jobs):
    """Job names with every job after the jobs it needs; ties keep their file order."""
    order, done = [], set()

    def visit(name, path):
        if name in done or name in path:
            return
        job = jobs[name]
        for need in (needs_of(job) if isinstance(job, dict) else []):
            if need in jobs:
                visit(need, path | {name})
        done.add(name)
        order.append(name)
    for name in jobs:
        visit(name, frozenset())
    return order


def entry_state(name, job, jobs, job_state, job_outputs, is_gate, condition_problem):
    """How a job is entered, from its needs and its condition, as GitHub would decide.

    Returns (state, problem, note). The state is "ran" (entered unconditionally), "branch"
    (entered only if an upstream outcome the checker did not establish goes one way),
    "unsettled" (entered only if a job it needs succeeds, which depends on a step the checker
    does not execute, so its fixtures are NOT_RUN), "skipped" (GitHub would skip it) or
    "failed" (an upstream or own problem is reported).
    Only a condition that compares an upstream job output with a literal is evaluated."""
    if is_gate:
        return "branch", None, None
    upstream = [(need, job_state.get(need, "failed")) for need in needs_of(job) if need in jobs]
    for need, state in upstream:
        if state == "failed":
            return "failed", None, f"needs {need!r}, which the checker could not qualify"
    for need, state in upstream:
        if state == "skipped":
            return "skipped", None, f"needs {need!r}, which is skipped"
    for need, state in upstream:
        if state == "unsettled":
            return "unsettled", None, (f"needs {need!r}, whose success depends on a step the checker "
                                       "does not execute")
    state = "branch" if any(s == "branch" for _, s in upstream) else "ran"
    raw = job.get("if")
    if raw is None:
        return state, None, None
    if condition_problem:
        return "failed", None, None
    match = OUTPUT_CONDITION.fullmatch(str(raw).strip())
    if not match or match.group(1) not in needs_of(job):
        return "failed", f"job condition {raw!r} in {name!r} is not evaluated by the checker; the job is NOT_RUN", None
    producer, output, op, literal = match.groups()
    if output not in ((jobs.get(producer) or {}).get("outputs") or {}):
        value = ""  # GitHub evaluates an undeclared output as empty
    else:
        value = job_outputs.get(producer, {}).get(output)
    if value is None:
        return "branch", None, (f"condition on needs.{producer}.outputs.{output}, which the checker "
                                "does not resolve; fixtures run as one branch")
    if not (value.isascii() and literal.isascii()):
        return "branch", None, (f"condition on needs.{producer}.outputs.{output} compares non-ASCII text, whose "
                                "case-insensitive comparison the checker does not reproduce; fixtures run as one branch")
    # GitHub Actions compares strings without regard to case.
    if (value.lower() == literal.lower()) != (op == "=="):
        return "skipped", None, "condition is false for the locally resolved output"
    return state, None, None


def check_file(path, yaml, names, documented, execute, supplied=None, callers=()):
    """Check one template. ``supplied`` holds a caller's ``with`` inputs when this file is
    checked as a reusable workflow on behalf of ``callers``."""
    problems, notes, job_outputs, job_state = [], {}, {}, {}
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
    for name in dependency_order(jobs):
        job = jobs[name]
        if not isinstance(job, dict):
            problems.append(f"job {name!r} is not a mapping")
            continue
        if "permissions" in job and any(v != "read" for v in dict(job["permissions"]).values()):
            problems.append(f"job {name!r} elevates permissions")
        for need in needs_of(job):
            if need not in jobs:
                problems.append(f"job {name!r} needs unknown job {need!r}")
        is_gate, condition_problem = job_condition(job.get("if"))
        if condition_problem:
            problems.append(f"{name}: {condition_problem}")
        state, entry_problem, entry_note = entry_state(name, job, jobs, job_state, job_outputs,
                                                       is_gate, condition_problem)
        if entry_note and state == "branch":
            notes.setdefault("branch_jobs", {})[name] = entry_note
        elif entry_note and state == "skipped":
            notes.setdefault("skipped_jobs", {})[name] = entry_note
        blocked = None  # why later fixture steps in this job cannot be executed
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
                # Run the callee's fixtures with this job's inputs, as GitHub would. GitHub does
                # not run the call when this job is not entered, or is entered only if a job it
                # needs succeeds and the checker cannot establish that: then the callee is checked
                # without executing its fixtures, which are NOT_RUN.
                held = state in ("failed", "skipped", "unsettled")
                if held:
                    reason = ("job runs only if a job it needs succeeds" if state == "unsettled"
                              else "job is not entered")
                    notes.setdefault("fixture_not_run", []).append(
                        f"{callee.name} via {name!r}: callee fixtures not executed: {reason} "
                        f"({entry_note or 'its condition is not evaluated'})")
                sub_report = check_file(callee, yaml, names, documented, execute and not held,
                                        supplied=dict(job.get("with") or {}),
                                        callers=callers + (path.resolve(),))
                notes.setdefault("fixture_runs", []).extend(
                    f"{callee.name}: {run}" for run in sub_report["notes"].get("fixture_runs", []))
                for n in sub_report["notes"].get("fixture_not_run", []):
                    notes.setdefault("fixture_not_run", []).append(f"{callee.name} via {name!r}: {n}")
                # Every problem the callee has under this job's inputs is the caller's problem:
                # the caller qualifies only if what it calls qualifies.
                problems.extend(f"{callee.name} via {name!r}: {p}" for p in sub_report["problems"])
                if sub_report["problems"]:
                    state = "failed"
            state = state if state in ("failed", "skipped", "unsettled") else "branch"  # callee outcome is not modelled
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
            tolerated = step.get("continue-on-error") is True
            if "${{" in script:
                problems.append(f"expression interpolated directly into a run script in {name!r}")
            if shutil.which("bash"):
                syntax = subprocess.run(["bash", "-n", "-c", script], capture_output=True, text=True)
                if syntax.returncode:
                    problems.append(f"shell syntax error in {name!r}: {syntax.stderr.strip()}")
            calls, unsupported = fixture_calls(script)
            for call in unsupported:
                problems.append(f"unsupported fixture command syntax NOT_RUN in {name!r}: {call}")
            for module, tokens in calls:
                if not (ROOT / module).is_file():
                    problems.append(f"missing fixture {module}")
                positional = [t for t in tokens if not t.startswith("-")]
                for token in tokens:
                    if VARIABLE_TOKEN.fullmatch(token):
                        values, unbound = arg_values("$" + VARIABLE_TOKEN.fullmatch(token).group(1),
                                                     step, job, doc, matrix, supplied)
                        if unbound:
                            problems.append(f"argument binding NOT_RUN for {module} in {name!r}: {unbound}")
                if module == "proofs/patterns.py" and len(positional) == 1:
                    token = positional[0]
                    var = VARIABLE_TOKEN.fullmatch(token)
                    values = arg_values("$" + var.group(1), step, job, doc, matrix, supplied)[0] if var else [token]
                    for value in values:
                        if value not in names and value != CALLER:
                            problems.append(f"unknown pattern {value!r}")
            if not calls:
                if not tolerated and not is_gate:
                    blocked = blocked or f"follows a step the checker does not execute ({script.strip().splitlines()[0]!r})"
                continue
            context = run_context(step, job, doc)
            if context:
                problems.append(f"fixture step {describe_calls(calls, {})} in {name!r}: {context}, which the "
                                "checker does not reproduce (it runs from the repository root with bash); NOT_RUN")
                blocked = blocked or "follows a fixture step that was not executed"
                if not tolerated:
                    state = "failed"
                continue
            if calls and "if" in step:
                problems.append(f"fixture step {describe_calls(calls, {})} in {name!r} has an if condition, "
                                "which the checker does not evaluate (NOT_RUN)")
                blocked = blocked or "follows a fixture step that was not executed"
                continue
            if unsupported or not execute:
                blocked = blocked or "follows a fixture step that was not executed"
                continue
            if any(not (ROOT / module).is_file() for module, _ in calls):
                blocked = blocked or "follows a fixture step that was not executed"
                continue
            if entry_problem:
                problems.append(entry_problem)
                entry_problem = None
            if state == "unsettled":
                notes.setdefault("fixture_not_run", []).append(
                    f"{describe_calls(calls, {})} in {name!r}: job runs only if a job it needs succeeds "
                    f"({entry_note})")
                continue
            if state in ("failed", "skipped"):
                notes.setdefault("fixture_not_run", []).append(
                    f"{describe_calls(calls, {})} in {name!r}: job is not entered "
                    f"({entry_note or 'its condition is not evaluated'})")
                continue
            if blocked:
                problems.append(f"fixture step {describe_calls(calls, {})} in {name!r} {blocked}, "
                                "so it is NOT_RUN")
                if not tolerated:
                    state = "failed"
                continue
            environments, unresolved, caller = step_environments(step, job, doc, matrix, supplied, jobs, job_outputs)
            if caller:
                notes.setdefault("fixture_not_run", []).append(
                    f"{describe_calls(calls, {})} in {name!r}: input is supplied by a caller; executed only through callers")
                blocked = blocked or "follows a fixture step that was not executed"
                continue
            if unresolved:
                problems.append(f"{unresolved} (for {describe_calls(calls, {})} in {name!r})")
                blocked = blocked or "follows a fixture step that was not executed"
                state = "failed"
                continue
            for env in environments:
                shown = describe_calls(calls, env)
                rc, written = run_step(script, env)
                notes.setdefault("fixture_runs", []).append(f"{shown} -> {rc}")
                if rc:
                    problems.append(f"fixture command failed: {shown}")
                    if not tolerated:
                        blocked = blocked or "follows a fixture step that failed"
                        state = "failed"
                elif step.get("id"):
                    try:
                        step_outputs.setdefault(step["id"], {}).update(parse_github_output(written))
                    except ValueError as exc:
                        problems.append(f"step {step['id']!r} in {name!r} wrote invalid GITHUB_OUTPUT: {exc}")
        if entry_problem:
            problems.append(entry_problem)
            state = "failed"
        if blocked and state in ("ran", "branch"):
            # A step the checker did not execute decides whether this job succeeds, and so
            # whether GitHub runs the jobs that need it: those are NOT_RUN, not run on its outputs.
            state = "unsettled"
            notes.setdefault("unsettled_jobs", {})[name] = blocked
        elif state == "unsettled":
            notes.setdefault("unsettled_jobs", {})[name] = entry_note
        job_state[name] = state
        if "uses" not in job and state in ("ran", "branch"):
            job_outputs[name] = resolve_job_outputs(job, step_outputs)
        if is_gate:
            notes.setdefault("gates", {})[name] = gate_truth_table(job, jobs, problems, doc)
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
