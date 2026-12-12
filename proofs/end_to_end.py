#!/usr/bin/env python3
"""R14: a minimal end-to-end pipeline, from build to deployment readback.

A tiny pricing package is written into a temporary directory and carried
through five stages: build once, test the built artifact, record a release,
deploy to a disposable target directory, and read the target back. Every
stage is judged by what can be read back, never by its own exit status.
Four scenarios add one adverse condition each: a failed test, an
incompatible interface and a truncated copy during deployment.

Nothing here touches a network, a credential, a service or a real target:
a directory with a pointer file stands in for an environment. The example
teaches the difference between build, qualification, delivery and
deployment; it does not qualify any provider's deployment feature.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile

ACCEPTED_INTERFACE = 2
PROBE = [[2, 150], [1, 99]]
PROBE_TOTAL = 399
STAGES = ("build", "test", "release", "deploy", "readback")
DEFECTS = ("trust_exit_status", "deploy_on_test_failure", "skip_interface_check", "no_rollback")

PRICING = '''VERSION = "{version}"
INTERFACE = {interface}


def total(items):
    """Sum of quantity times unit price, in cents."""
    return sum({expr} for qty, price in items)
'''
MAIN = '''import json
import sys

from shop import pricing

items = json.loads(sys.argv[1])
out = {{"version": pricing.VERSION, "interface": pricing.INTERFACE, "{field}": pricing.total(items)}}
print(json.dumps(out, sort_keys=True))
'''
TEST = '''import unittest

from shop import pricing


class T(unittest.TestCase):
    def test_total(self):
        self.assertEqual(pricing.total([(2, 150), (1, 99)]), 399)

    def test_empty(self):
        self.assertEqual(pricing.total([]), 0)

    def test_interface(self):
        self.assertEqual(pricing.INTERFACE, {interface})
'''


def source(version, interface=2, expr="qty * price", field="total"):
    return {"shop/__init__.py": "", "shop/pricing.py": PRICING.format(version=version, interface=interface, expr=expr),
            "__main__.py": MAIN.format(field=field), "tests/test_pricing.py": TEST.format(interface=interface)}


# case -> (description, source, truncate copy)
SCENARIOS = {
    "E1": ("v1.1, a refactor", source("1.1", expr="price * qty"), False),
    "E2": ("v1.1 with a pricing bug", source("1.1", expr="qty + price"), False),
    "E3": ("v2.0, interface 3, tests updated", source("2.0", interface=3, field="total_cents"), False),
    "E4": ("v1.1 with a truncated copy", source("1.1", expr="price * qty"), True),
}
BASELINE = source("1.0")

# Registered on issue 19: case -> (stages reached, disposition, version served after)
REGISTERED = {
    "E1": (["build", "test", "release", "deploy", "readback"], "deployed and verified", "1.1"),
    "E2": (["build", "test"], "rejected at test", "1.0"),
    "E3": (["build", "test", "release", "deploy"], "refused at deploy: interface not accepted", "1.0"),
    "E4": (["build", "test", "release", "deploy", "readback", "rollback", "readback"],
           "deployment failed, rolled back", "1.0"),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def build(files, out):
    """Build once: a zip application with fixed timestamps and sorted entries."""
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(n for n in files if not n.startswith("tests/")):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            z.writestr(info, files[name])
    return digest(out)


def test_artifact(artifact, files, work):
    """Run the tests against the built artifact, not the source tree."""
    tests = os.path.join(work, "tests")
    os.makedirs(tests, exist_ok=True)
    for name, text in files.items():
        if name.startswith("tests/"):
            with open(os.path.join(work, name), "w", encoding="utf-8") as f:
                f.write(text)
    env = dict(os.environ, PYTHONPATH=artifact)
    p = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", tests], cwd=work, env=env,
                       capture_output=True, text=True, timeout=60)
    return p.returncode == 0


def run_artifact(path):
    p = subprocess.run([sys.executable, "-B", path, json.dumps(PROBE)], capture_output=True, text=True, timeout=60)
    try:
        return json.loads(p.stdout) if p.returncode == 0 else None
    except ValueError:
        return None


def serving(target):
    """What the target serves now, read back from the target alone."""
    pointer = os.path.join(target, "current")
    if not os.path.exists(pointer):
        return None
    with open(pointer, encoding="utf-8") as f:
        name = f.read().strip()
    path = os.path.join(target, "releases", name)
    out = run_artifact(path) if os.path.exists(path) else None
    return dict(release=name, digest=digest(path) if os.path.exists(path) else None, output=out)


def readback_ok(target, release):
    now = serving(target)
    out = now and now["output"]
    return bool(out and now["digest"] == release["digest"] and out.get("version") == release["version"]
                and out.get("interface") == ACCEPTED_INTERFACE and out.get("total") == PROBE_TOTAL)


def deploy(artifact, release, target, truncate):
    """Copy into releases/ then swap the pointer. Returns the copy step's own exit status.

    A release already on the target with the same digest is reused, never rewritten, so
    redeploying the serving release cannot destroy the copy that rollback would restore.
    Any other copy goes to a staging file first and is renamed into place."""
    os.makedirs(os.path.join(target, "releases"), exist_ok=True)
    name = release["digest"][:12]
    path = os.path.join(target, "releases", name)
    if not (os.path.exists(path) and digest(path) == release["digest"]):
        with open(artifact, "rb") as f:
            data = f.read()
        staging = path + ".staging"
        with open(staging, "wb") as f:
            f.write(data[: len(data) // 2] if truncate else data)
        os.replace(staging, path)
    tmp = os.path.join(target, "current.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(name)
    os.replace(tmp, os.path.join(target, "current"))
    return 0


def pipeline(files, target, work, truncate=False, defect=None):
    stages = []
    artifact = os.path.join(work, "app.pyz")
    stages.append("build")
    built = build(files, artifact)
    stages.append("test")
    passed = test_artifact(artifact, files, work)
    if not passed and defect != "deploy_on_test_failure":
        return stages, "rejected at test"
    stages.append("release")
    meta = run_artifact(artifact) or {}
    release = dict(version=meta.get("version"), interface=meta.get("interface"), digest=built)
    stages.append("deploy")
    if release["interface"] != ACCEPTED_INTERFACE and defect != "skip_interface_check":
        return stages, "refused at deploy: interface not accepted"
    before = serving(target)
    prior = before["release"] if before else None
    code = deploy(artifact, release, target, truncate)
    if defect == "trust_exit_status":
        return stages, "deployed and verified" if code == 0 else "deployment failed"
    stages.append("readback")
    if readback_ok(target, release):
        return stages, "deployed and verified"
    if defect == "no_rollback":
        return stages, "deployment failed, not recovered"
    stages.append("rollback")
    if prior is None:
        os.remove(os.path.join(target, "current"))
        return stages, "deployment failed, nothing to roll back to"
    tmp = os.path.join(target, "current.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(prior)
    os.replace(tmp, os.path.join(target, "current"))
    stages.append("readback")
    restored = serving(target)
    ok = bool(restored and restored["output"] and restored["output"].get("total") == PROBE_TOTAL
              and restored["release"] == prior)
    return stages, "deployment failed, rolled back" if ok else "deployment failed, rollback failed"


def seed(target, work):
    """Put v1.0 on the target through the same pipeline."""
    stages, disposition = pipeline(BASELINE, target, work)
    require(disposition == "deployed and verified", f"baseline deployment: {disposition}")
    return serving(target)


def run_case(case, defect=None):
    _, files, truncate = SCENARIOS[case]
    with tempfile.TemporaryDirectory() as root:
        target = os.path.join(root, "target")
        os.makedirs(target)
        os.makedirs(os.path.join(root, "seed"))
        os.makedirs(os.path.join(root, "work"))
        before = seed(target, os.path.join(root, "seed"))
        stages, disposition = pipeline(files, target, os.path.join(root, "work"), truncate, defect)
        after = serving(target)
    return dict(stages=stages, disposition=disposition, before=before["output"],
                after=after["output"], after_release_changed=after["release"] != before["release"])


def report(defect=None):
    require(defect is None or defect in DEFECTS, f"unknown defect {defect}")
    cases = {c: dict(change=SCENARIOS[c][0], **run_case(c, defect)) for c in SCENARIOS}
    deviations = []
    for c, (stages, disposition, version) in REGISTERED.items():
        got = cases[c]
        served = got["after"]["version"] if got["after"] else None
        if (got["stages"], got["disposition"], served) != (stages, disposition, version):
            deviations.append(f"{c}: {got['stages']} / {got['disposition']} / serves {served}; registered "
                              f"{stages} / {disposition} / serves {version}")
    return dict(experiment="R14 end-to-end example: build, test, release, deploy, readback (local, disposable)",
                accepted_interface=ACCEPTED_INTERFACE, probe=PROBE, probe_total=PROBE_TOTAL, defect=defect,
                cases=cases, deviations=deviations,
                boundary="a directory and pointer file stand in for an environment; no provider feature is qualified")


def main(argv):
    require(len(argv) <= 1 and (not argv or argv[0] in DEFECTS),
            f"usage: end_to_end.py [{'|'.join(DEFECTS)}]")
    out = report(argv[0] if argv else None)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 1 if out["deviations"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
