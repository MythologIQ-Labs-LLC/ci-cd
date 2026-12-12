#!/usr/bin/env python3
"""R09: artifact identity, provenance and target semantics as separate checks.

Builds a small C subject with the compilers actually present (gcc, clang) and a
Python zipapp run under the interpreters actually present (3.11, 3.12, 3.13),
then passes each case through three recorded checks: identity (digest equals
the provenance subject), provenance (trusted builder, expected source and a
rebuild that reproduces the digest) and target semantics (the artifact runs in
the target and matches a hand-derived oracle). Environments that are not
present are NOT_RUN; nothing is claimed for them.

`--evidence` prints machine-specific observations (tool versions, digests,
outputs). The default output holds only dispositions.
"""
import hashlib
import io
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import zipfile

TABLE = "3 1 4 1 5 9 2 6\n"
ORACLE = "count=8 sum=31 max=9"
BATCH_ORACLE = ORACLE + " batches=3"
TRUSTED = {"local-gcc", "local-clang", "local-zipapp"}
INTERPRETERS = ("python3.11", "python3.12", "python3.13")
NOT_RUN_PLATFORMS = ("windows-x86_64", "macos-arm64", "linux-arm64")

C_SOURCE = r'''#include <stdio.h>
int main(void) {
    FILE *f = fopen("table.txt", "r");
    if (!f) { fprintf(stderr, "missing table.txt\n"); return 2; }
    long count = 0, sum = 0, max = 0, v;
    while (fscanf(f, "%ld", &v) == 1) { if (count == 0 || v > max) max = v; count++; sum += v; }
    fclose(f);
    printf("count=%ld sum=%ld max=%ld\n", count, sum, max);
    return 0;
}
'''
# Defective: forgets to update max after the first value.
C_DEFECTIVE = C_SOURCE.replace("if (count == 0 || v > max) max = v;", "if (count == 0) max = v;")

PY_APP = '''import sys
def main():
    try:
        values = [int(x) for x in open("table.txt").read().split()]
    except FileNotFoundError:
        print("missing table.txt", file=sys.stderr)
        return 2
    out = f"count={len(values)} sum={sum(values)} max={max(values)}"
    BATCHED
    print(out)
    return 0
sys.exit(main())
'''
PLAIN_APP = PY_APP.replace("    BATCHED\n", "")
BATCH_APP = PY_APP.replace("    BATCHED\n", "    import itertools\n    out += f\" batches={len(list(itertools.batched(values, 3)))}\"\n")

# Registered dispositions (issue 14). (case, target) -> (disposition, rejected_at)
REGISTERED = {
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


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tool_version(cmd):
    try:
        out = subprocess.run([cmd, "--version"], capture_output=True, text=True, timeout=20)
        return (out.stdout or out.stderr).splitlines()[0].strip()
    except (OSError, IndexError, subprocess.TimeoutExpired):
        return None


def resolve_interpreter(name):
    """The executable the selected interpreter really is.

    A launcher such as a version-manager shim chooses its Python from the
    caller's environment, so it is asked under that environment which
    executable it runs; the subject then runs that executable directly with
    a clean environment. A launcher that cannot start Python even in the
    caller's environment (a shim for a version that is not selected or not
    installed) gives None, so its cases are NOT_RUN rather than executed.
    A Python that runs but does not name its executable is used as found.
    """
    found = shutil.which(name)
    if found is None:
        return None
    try:
        out = subprocess.run([found, "-c", "import sys; print(sys.executable)"],
                             capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    real = out.stdout.strip()
    return real if real and os.path.isfile(real) else found


def interpreter_state(name):
    """(usable, reason when not usable) for one target interpreter."""
    if shutil.which(name) is None:
        return False, "interpreter not present"
    if resolve_interpreter(name) is None:
        return False, "interpreter launcher present but does not start Python here"
    return True, None


class Lab:
    def __init__(self, root, defect=None):
        self.root, self.defect = root, defect
        self.sources = {sha(C_SOURCE.encode()): C_SOURCE, sha(C_DEFECTIVE.encode()): C_DEFECTIVE}
        self.evidence = {}
        self.n = 0

    def tmp(self):
        self.n += 1
        d = os.path.join(self.root, f"d{self.n}")
        os.makedirs(d)
        return d

    # ------------------------------------------------------------ producers
    def build_native(self, compiler, source):
        d = self.tmp()
        open(os.path.join(d, "subject.c"), "w").write(source)
        subprocess.run([compiler, "-O2", "-o", "subject", "subject.c"], cwd=d, check=True,
                       capture_output=True, timeout=120)
        data = open(os.path.join(d, "subject"), "rb").read()
        statement = dict(subject=dict(name="subject", sha256=sha(data)), builder=f"local-{compiler}",
                         toolchain=compiler, params=["-O2"], source_sha256=sha(source.encode()), interface=1)
        return data, statement

    def build_zipapp(self, app, interface=1):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            for name, text in (("__main__.py", app), ("manifest.json", json.dumps(dict(interface=interface)))):
                z.writestr(zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0)), text)
        data = buf.getvalue()
        statement = dict(subject=dict(name="subject.pyz", sha256=sha(data)), builder="local-zipapp",
                         toolchain="zipfile", params=[], source_sha256=sha(app.encode()), interface=interface)
        return data, statement

    # ------------------------------------------------------------ checks
    def check_identity(self, data, statement):
        return sha(data) == statement["subject"]["sha256"]

    def check_provenance(self, statement, kind):
        if statement["builder"] not in TRUSTED:
            return False, "untrusted builder"
        if kind != "native":
            return True, "trusted builder"
        source = self.sources.get(statement["source_sha256"])
        if source is None:
            return False, "unknown source"
        if self.defect == "trust_label":
            return True, "label accepted without rebuild"
        rebuilt, _ = self.build_native(statement["toolchain"], source)
        if sha(rebuilt) != statement["subject"]["sha256"]:
            return False, "rebuild under the claimed toolchain does not reproduce the digest"
        return True, "rebuild reproduces the digest"

    def check_semantics(self, data, kind, target, oracle, resource=True, required_interface=1):
        if self.defect == "skip_semantics":
            return True, "skipped"
        d = self.tmp()
        if resource:
            open(os.path.join(d, "table.txt"), "w").write(TABLE)
        if kind == "native":
            path = os.path.join(d, "subject")
            open(path, "wb").write(data)
            os.chmod(path, 0o755)
            cmd = [path]
        else:
            try:
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    declared = json.loads(z.read("manifest.json"))["interface"]
            except (zipfile.BadZipFile, KeyError, ValueError) as e:
                return False, f"invalid archive: {type(e).__name__}"
            if declared != required_interface and self.defect != "ignore_interface":
                return False, f"interface {declared}, consumer requires {required_interface}"
            path = os.path.join(d, "subject.pyz")
            open(path, "wb").write(data)
            cmd = [resolve_interpreter(target), path]
        out = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=30,
                             env={"PATH": os.environ.get("PATH", ""), "PYTHONDONTWRITEBYTECODE": "1"})
        got = out.stdout.strip()
        self.evidence.setdefault("outputs", []).append(dict(target=target, exit=out.returncode, stdout=got,
                                                             stderr=out.stderr.strip().splitlines()[-1:]))
        if out.returncode != 0:
            return False, f"exit {out.returncode}"
        return (got == oracle), ("matches oracle" if got == oracle else f"output {got!r}")

    def gate(self, case, target, data, statement, kind, oracle, **semantic):
        identity = self.check_identity(data, statement)
        provenance, why_p = self.check_provenance(statement, kind)
        semantics, why_s = self.check_semantics(data, kind, target, oracle, **semantic)
        if self.defect == "identity_off":
            identity = True
        rejected = next((n for n, ok in (("identity", identity), ("provenance", provenance),
                                         ("semantics", semantics)) if not ok), None)
        self.evidence.setdefault("digests", {})[f"{case}@{target}"] = sha(data)
        return dict(case=case, target=target, disposition="promote" if rejected is None else "reject",
                    rejected_at=rejected, identity=identity, provenance=provenance, provenance_note=why_p,
                    semantics=semantics, semantics_note=why_s)


def not_run(case, target, why, defect):
    disposition = "promote" if defect == "not_run_as_promote" else "NOT_RUN"
    return dict(case=case, target=target, disposition=disposition, rejected_at=None, reason=why)


def run_cases(defect=None):
    rows = []
    native_ok = platform.system() == "Linux" and platform.machine() in ("x86_64", "AMD64")
    have = {c: shutil.which(c) is not None for c in ("gcc", "clang")}
    why_not = {}
    for i in INTERPRETERS:
        have[i], why_not[i] = interpreter_state(i)
    with tempfile.TemporaryDirectory() as root:
        lab = Lab(root, defect)
        # Each native case needs only the compilers it uses; C8 alone needs both.
        gcc_ok, clang_ok = native_ok and have["gcc"], native_ok and have["clang"]
        missing = lambda need: (f"{need} not present" if native_ok else "native platform not present")
        gcc = clang = gcc_st = clang_st = None
        if gcc_ok:
            gcc, gcc_st = lab.build_native("gcc", C_SOURCE)
        if clang_ok:
            clang, clang_st = lab.build_native("clang", C_SOURCE)
        if gcc_ok:
            rows.append(lab.gate("C1-gcc", "linux-x86_64", gcc, gcc_st, "native", ORACLE))
        else:
            rows.append(not_run("C1-gcc", "linux-x86_64", missing("gcc"), defect))
        if clang_ok:
            rows.append(lab.gate("C2-clang", "linux-x86_64", clang, clang_st, "native", ORACLE))
        else:
            rows.append(not_run("C2-clang", "linux-x86_64", missing("clang"), defect))
        if gcc_ok:
            again, _ = lab.build_native("gcc", C_SOURCE)
            rows.append(dict(case="C3-gcc-rebuild", target="linux-x86_64", rejected_at=None,
                             disposition="reproduced" if sha(again) == sha(gcc) else "not reproduced",
                             differs_from_clang=(sha(gcc) != sha(clang)) if clang_ok else None))
            rows.append(lab.gate("C6-absent-resource", "linux-x86_64", gcc, gcc_st, "native", ORACLE,
                                 resource=False))
        else:
            for case in ("C3-gcc-rebuild", "C6-absent-resource"):
                rows.append(not_run(case, "linux-x86_64", missing("gcc"), defect))
        if gcc_ok and clang_ok:
            rows.append(lab.gate("C8-mislabelled", "linux-x86_64", clang,
                                 dict(gcc_st, subject=dict(name="subject", sha256=sha(clang))), "native", ORACLE))
        else:
            rows.append(not_run("C8-mislabelled", "linux-x86_64", missing("gcc and clang"), defect))
        if gcc_ok:
            rows.append(lab.gate("C9-untrusted-builder", "linux-x86_64", gcc,
                                 dict(gcc_st, builder="unknown-runner"), "native", ORACLE))
            bad, bad_st = lab.build_native("gcc", C_DEFECTIVE)
            rows.append(lab.gate("C10-defective-source", "linux-x86_64", bad, bad_st, "native", ORACLE))
        else:
            for case in ("C9-untrusted-builder", "C10-defective-source"):
                rows.append(not_run(case, "linux-x86_64", missing("gcc"), defect))
        plain, plain_st = lab.build_zipapp(PLAIN_APP)
        batch, batch_st = lab.build_zipapp(BATCH_APP)
        for interp in INTERPRETERS:
            if not have[interp]:
                rows.append(not_run("C4-zipapp", interp, why_not[interp], defect))
                rows.append(not_run("C5-batched", interp, why_not[interp], defect))
                continue
            rows.append(lab.gate("C4-zipapp", interp, plain, plain_st, "zipapp", ORACLE))
            rows.append(lab.gate("C5-batched", interp, batch, batch_st, "zipapp", BATCH_ORACLE))
        target = "python3.13" if have["python3.13"] else None
        if target:
            rows.append(lab.gate("C7-truncated", target, plain[: len(plain) // 2], plain_st, "zipapp", ORACLE))
            rows.append(lab.gate("C11-interface-mismatch", target, plain, plain_st, "zipapp", ORACLE,
                                 required_interface=2))
        else:
            rows.append(not_run("C7-truncated", "python3.13", why_not["python3.13"], defect))
            rows.append(not_run("C11-interface-mismatch", "python3.13", why_not["python3.13"], defect))
        for p in NOT_RUN_PLATFORMS:
            rows.append(not_run("all", p, "platform not available in this environment", defect))
        evidence = dict(lab.evidence, platform=f"{platform.system()} {platform.machine()}",
                        tools={c: tool_version(c) for c in ("gcc", "clang") + INTERPRETERS if have[c]},
                        source_sha256={"subject.c": sha(C_SOURCE.encode()), "defective.c": sha(C_DEFECTIVE.encode())})
    return rows, evidence


def deviations(rows):
    found = []
    for r in rows:
        key = (r["case"], r["target"])
        if r["disposition"] == "NOT_RUN" or key not in REGISTERED:
            continue
        if (r["disposition"], r["rejected_at"]) != REGISTERED[key]:
            found.append(f"{key}: {r['disposition']} at {r['rejected_at']}, registered {REGISTERED[key]}")
    for r in rows:
        if r["target"] in NOT_RUN_PLATFORMS and r["disposition"] != "NOT_RUN":
            found.append(f"{r['target']}: unexecuted platform reported as {r['disposition']}")
    return found


def main(argv):
    rows, evidence = run_cases()
    if argv[:1] == ["--evidence"]:
        print(json.dumps(dict(rows=rows, evidence=evidence), indent=1, sort_keys=True))
        return 0
    found = deviations(rows)
    print(json.dumps(dict(
        experiment="R09 artifact identity, provenance and target semantics (local environments only)",
        oracle=ORACLE, rows=rows, deviations=found,
        executed=sum(r["disposition"] != "NOT_RUN" for r in rows),
        not_run=sum(r["disposition"] == "NOT_RUN" for r in rows)), indent=1, sort_keys=True))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
