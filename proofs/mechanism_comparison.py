#!/usr/bin/env python3
"""R13: compare test-selection mechanisms on matched changes, tests and oracle.

Question: which tests must run for a change? A small constructed Python package
is written into a temporary directory. Nine changes are applied one at a time;
every test file is then run for real, so each mechanism's selection can be
judged against what the full suite would have caught. A separate hand-written
fault roster records a fault no test detects. No product or vendor is assessed;
mechanisms that cannot run offline here are NOT_ASSESSED and are not scored.

One author wrote the fixture, the oracle and every mechanism, so adjudication
is not independent. `--measure` times traced and untraced runs as a raw,
machine-dependent observation; it does not change the registered decision.
"""
import ast
import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as F

BASE = {
    "pkg/__init__.py": "",
    "pkg/core.py": "def add(a, b):\n    return a + b\n\n\ndef unused_path(x):\n    return x * 2\n",
    "pkg/fmt.py": ("import json\nimport os\n\nfrom pkg import core\n\n\ndef total(items):\n"
                   "    with open(os.path.join(os.path.dirname(__file__), 'config.json')) as f:\n"
                   "        cfg = json.load(f)\n    return cfg['prefix'] + str(core.add(*items))\n"),
    "pkg/config.json": '{"prefix": "total="}\n',
    "pkg/plugins.py": "import importlib\n\n\ndef load(name):\n    return importlib.import_module('pkg.' + name)\n",
    "pkg/extra.py": "def greet():\n    return 'hello'\n",
    "docs/readme.md": "# Demo package\n",
    "test_core.py": ("import unittest\n\nfrom pkg import core\n\n\nclass T(unittest.TestCase):\n"
                     "    def test_add(self):\n        self.assertEqual(core.add(2, 3), 5)\n"),
    "test_fmt.py": ("import unittest\n\nfrom pkg import fmt\n\n\nclass T(unittest.TestCase):\n"
                    "    def test_total(self):\n        self.assertEqual(fmt.total((2, 3)), 'total=5')\n"),
    "test_plugins.py": ("import unittest\n\nfrom pkg import plugins\n\n\nclass T(unittest.TestCase):\n"
                        "    def test_extra(self):\n        self.assertEqual(plugins.load('extra').greet(), 'hello')\n"),
}
TESTS = ("test_core.py", "test_fmt.py", "test_plugins.py")

# change -> (edited files, test whose coverage record is missing, planted fault or None)
CHANGES = {
    "C1": ({"docs/readme.md": "# Demo package\n\nUsage notes.\n"}, None, None),
    "C2": ({"pkg/core.py": BASE["pkg/core.py"].replace("a + b", "a - b")}, None, "core.add subtracts"),
    "C3": ({"pkg/fmt.py": BASE["pkg/fmt.py"].replace("str(core.add(*items))", "str(core.add(*items)) + '!'")},
           None, "fmt.total appends a character"),
    "C4": ({"pkg/extra.py": BASE["pkg/extra.py"].replace("'hello'", "'hi'")}, None, "extra.greet changed"),
    "C5": ({"pkg/config.json": '{"prefix": "sum="}\n'}, None, "config prefix changed"),
    "C6": ({"pkg/core.py": BASE["pkg/core.py"].replace("a + b", "b + a")}, None, None),
    "C7": ({"test_core.py": BASE["test_core.py"] + "\n    def test_add_zero(self):\n"
            "        self.assertEqual(core.add(0, 4), 4)\n"}, None, None),
    "C8": ({"pkg/plugins.py": BASE["pkg/plugins.py"].replace("'pkg.' + name", "'pkg.' + name.upper()")},
           "test_plugins.py", "plugins.load resolves the wrong module"),
    "C9": ({"pkg/core.py": BASE["pkg/core.py"].replace("x * 2", "x * 3")}, None, "untested core.unused_path"),
}
MECHANISMS = ("F", "P", "IN", "IG", "CN", "CG")
TRACED = {"CN", "CG"}
NOT_ASSESSED = {
    "provider-native path filters": "runs in a hosted event pipeline; not executable offline in this fixture",
    "hosted test-impact service": "requires an external service and account; not executable offline",
    "build-graph dependency inference": "requires a build system declaring the graph; none in this fixture",
}
K = F(2)  # stipulated cost of a traced run relative to an untraced one
DEFECTS = ("oracle_from_incumbent", "unassessed_scored_zero", "rank_by_cost_only", "ignore_trace_overhead")

# Registered on issue 18.
ORACLE_FAILS = {"C1": [], "C2": ["test_core.py", "test_fmt.py"], "C3": ["test_fmt.py"], "C4": ["test_plugins.py"],
                "C5": ["test_fmt.py"], "C6": [], "C7": [], "C8": ["test_plugins.py"], "C9": []}
REGISTERED = {
    "runs": {"F": 27, "P": 24, "IN": 9, "IG": 17, "CN": 9, "CG": 13},
    "misses": {"F": [], "P": [], "IN": ["C4", "C5"], "IG": [], "CN": ["C5", "C8"], "CG": []},
    "escapes_all": ["C9"],
    "winner": ["IG"],
    "break_even_k": "17/16",
}

COVRUN = r'''
import json, os, sys, unittest
root = os.path.abspath(".")
seen = set()
def tracer(frame, event, arg):
    if event == "call":
        path = os.path.abspath(frame.f_code.co_filename)
        if path.startswith(root + os.sep):
            seen.add(os.path.relpath(path, root).replace(os.sep, "/"))
    return None
sys.settrace(tracer)
result = unittest.main(module=None, argv=["x", sys.argv[1][:-3]], exit=False).result
sys.settrace(None)
print("COVERAGE " + json.dumps(sorted(seen)))
'''


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def write(root, files):
    for rel, text in files.items():
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


def run_test(root, test):
    p = subprocess.run([sys.executable, "-B", "-m", "unittest", test[:-3]], cwd=root, capture_output=True,
                       text=True, timeout=60)
    return p.returncode == 0


def coverage_map(root):
    write(root, {"_covrun.py": COVRUN})
    cov = {}
    for test in TESTS:
        p = subprocess.run([sys.executable, "-B", "_covrun.py", test], cwd=root, capture_output=True, text=True,
                           timeout=60)
        line = [x for x in p.stdout.splitlines() if x.startswith("COVERAGE ")]
        require(len(line) == 1, f"no coverage record for {test}")
        cov[test] = {f for f in json.loads(line[0][9:]) if not f.startswith("<")}
    os.remove(os.path.join(root, "_covrun.py"))
    return cov


def module_of(rel):
    return rel[:-3].replace("/", ".").removesuffix(".__init__")


def import_graph(root):
    """Static imports per Python file, and the files that load modules dynamically."""
    files = sorted(os.path.relpath(os.path.join(d, n), root).replace(os.sep, "/")
                   for d, _, ns in os.walk(root) for n in ns if n.endswith(".py"))
    by_module = {module_of(f): f for f in files}
    edges, dynamic = {}, set()
    for f in files:
        tree = ast.parse(open(os.path.join(root, f), encoding="utf-8").read())
        out = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module] + [f"{node.module}.{a.name}" for a in node.names]
            elif isinstance(node, ast.Call):
                fn = node.func
                name = fn.attr if isinstance(fn, ast.Attribute) else getattr(fn, "id", None)
                if name in ("import_module", "__import__"):
                    dynamic.add(f)
                continue
            else:
                continue
            for n in names:
                parts = n.split(".")
                for i in range(1, len(parts) + 1):
                    target = by_module.get(".".join(parts[:i]))
                    if target and target != f:
                        out.add(target)
        edges[f] = out
    return edges, dynamic


def closure(edges, start):
    seen, todo = set(), [start]
    while todo:
        f = todo.pop()
        if f not in seen:
            seen.add(f)
            todo.extend(edges.get(f, ()))
    return seen


def select(mech, changed, edges, dynamic, cov, missing):
    tests = set(TESTS)
    code = [c for c in changed if c.endswith(".py")]
    pkg_noncode = [c for c in changed if c.startswith("pkg/") and not c.endswith(".py")]
    changed_tests = {c for c in changed if c in tests}
    if mech == "F":
        return tests
    if mech == "P":
        return set() if all(c.startswith("docs/") for c in changed) else tests
    if mech in ("IN", "IG"):
        if mech == "IG" and pkg_noncode:
            return tests
        picked = {t for t in tests if closure(edges, t) & set(code)} | changed_tests
        if mech == "IG" and any(c.startswith("pkg/") for c in code):
            picked |= {t for t in tests if closure(edges, t) & dynamic}
        return picked
    if mech in ("CN", "CG"):
        if mech == "CG" and pkg_noncode:
            return tests
        known = {t: s for t, s in cov.items() if t != missing}
        picked = {t for t, s in known.items() if s & set(changed)} | changed_tests
        if mech == "CG":
            picked |= tests - set(known)
        return picked
    raise RuntimeError(f"unknown mechanism {mech}")


def execute():
    with tempfile.TemporaryDirectory() as root:
        write(root, BASE)
        cov = coverage_map(root)
        edges, dynamic = import_graph(root)
        rows = {}
        for change, (edits, missing, fault) in CHANGES.items():
            write(root, edits)
            fails = sorted(t for t in TESTS if not run_test(root, t))
            c_edges, c_dynamic = import_graph(root)
            picks = {m: sorted(select(m, list(edits), c_edges, c_dynamic, cov, missing)) for m in MECHANISMS}
            rows[change] = dict(edited=sorted(edits), fault=fault, missing_record=missing, fails=fails, selected=picks)
            write(root, {rel: BASE[rel] for rel in edits})
        baseline_fails = [t for t in TESTS if not run_test(root, t)]
    require(baseline_fails == [], f"restored fixture fails {baseline_fails}")
    return dict(coverage={t: sorted(s) for t, s in cov.items()},
                imports={f: sorted(v) for f, v in edges.items()}, dynamic=sorted(dynamic), changes=rows)


def evaluate(obs, defect=None):
    misses, runs, escapes = {}, {}, []
    for change, row in obs["changes"].items():
        oracle_fault = CHANGES[change][2] is not None
        detected_by_suite = bool(row["fails"])
        if defect == "oracle_from_incumbent":
            oracle_fault = detected_by_suite
        if oracle_fault and not detected_by_suite:
            escapes.append(change)
    for m in MECHANISMS:
        runs[m] = sum(len(r["selected"][m]) for r in obs["changes"].values())
        misses[m] = [c for c, r in obs["changes"].items() if r["fails"] and not set(r["fails"]) & set(r["selected"][m])]
    k = F(1) if defect == "ignore_trace_overhead" else K
    cost = {m: (runs[m] + len(TESTS)) * k if m in TRACED else F(runs[m]) for m in MECHANISMS}
    if defect == "rank_by_cost_only":
        # Registered defect: rank by test-file runs alone, ignoring misses and tracing.
        eligible = {m: F(runs[m]) for m in MECHANISMS}
    else:
        eligible = {m: c for m, c in cost.items() if not misses[m]}
    if defect == "unassessed_scored_zero":
        eligible.update({name: F(0) for name in NOT_ASSESSED})
    best = min(eligible.values())
    winner = sorted(m for m, c in eligible.items() if c == best)
    traced_runs = runs["CG"] + len(TESTS)
    break_even = F(runs["IG"], traced_runs)
    return dict(runs=runs, misses=misses, escapes_all=escapes, cost={m: str(c) for m, c in cost.items()},
                eligible=sorted(m for m in eligible if m in MECHANISMS), winner=winner, break_even_k=str(break_even),
                not_assessed=NOT_ASSESSED, stipulated_k=str(K))


def report(defect=None):
    require(defect is None or defect in DEFECTS, f"unknown defect {defect}")
    obs = execute()
    ev = evaluate(obs, defect)
    deviations = [f"{c}: suite fails {r['fails']}, oracle {ORACLE_FAILS[c]}" for c, r in obs["changes"].items()
                  if r["fails"] != ORACLE_FAILS[c]]
    for key in ("runs", "misses", "escapes_all", "winner", "break_even_k"):
        if ev[key] != REGISTERED[key]:
            deviations.append(f"{key}: {ev[key]}, registered {REGISTERED[key]}")
    return dict(experiment="R13 test-selection mechanisms on matched changes (local, constructed package)",
                independence="fixture, oracle and mechanisms share one author; adjudication is not independent",
                defect=defect, observations=obs, evaluation=ev, deviations=deviations)


def measure(repeats=7):
    with tempfile.TemporaryDirectory() as root:
        write(root, BASE)
        write(root, {"_covrun.py": COVRUN})
        plain, traced = [], []
        for _ in range(repeats):
            for test in TESTS:
                t0 = time.perf_counter()
                run_test(root, test)
                plain.append(time.perf_counter() - t0)
                t0 = time.perf_counter()
                subprocess.run([sys.executable, "-B", "_covrun.py", test], cwd=root, capture_output=True, timeout=60)
                traced.append(time.perf_counter() - t0)
    mp, mt = statistics.median(plain), statistics.median(traced)
    return dict(observation="wall seconds per test-file subprocess on this machine; includes interpreter start-up",
                python=sys.version.split()[0], repeats=repeats, plain_median=round(mp, 4), traced_median=round(mt, 4),
                measured_k=round(mt / mp, 3), break_even_k=REGISTERED["break_even_k"],
                note="machine-dependent raw observation; not compared across machines; registered decision uses k=2")


def main(argv):
    if argv == ["--measure"]:
        print(json.dumps(measure(), indent=1, sort_keys=True))
        return 0
    require(len(argv) <= 1 and (not argv or argv[0] in DEFECTS),
            f"usage: mechanism_comparison.py [--measure | {'|'.join(DEFECTS)}]")
    out = report(argv[0] if argv else None)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 1 if out["deviations"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
