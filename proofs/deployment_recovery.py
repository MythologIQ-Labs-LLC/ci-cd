#!/usr/bin/env python3
"""R10: deployed, observed and recovered as separate outcomes, checked by readback.

A disposable SQLite file stands in for a deployment target. It holds the route
(prior version, candidate version and candidate weight), an artifact store,
the schema version and an orders table. Requests are real local transactions
against that file; versions, faults and arrival order are constructed. Every
disposition comes from an independent readback of the target, never from a
step's own exit status. No network, service, secret or real platform is used.
"""
import hashlib
import json
import os
import sqlite3
import sys
import tempfile

SEED = 20
STAGES = (10, 50, 100)
REQUESTS = 100

VERSIONS = {
    "v1": dict(column="amount", fault=None, corrupt=False),
    "v2": dict(column="amount", fault=None, corrupt=False),
    "v2-faulty": dict(column="amount", fault=20, corrupt=False),
    "v2-contract": dict(column="amount_cents", fault=None, corrupt=False),
    "v2-corrupting": dict(column="amount", fault=None, corrupt=True),
    "v2.1": dict(column="amount", fault=None, corrupt=False),
}
DEFECTS = ("trust_exit_status", "gate_candidate_only", "route_only_recovery", "missing_as_zero",
           "no_integrity")

# Registered dispositions (issue 15, with the amendment). case -> (disposition, rows, sum)
REGISTERED = {
    "D1": ("deployed and observed", 320, 15360),
    "D2": ("recovered", 215, 10105),
    "D3": ("not recovered", 30, 670),
    "D4": ("rollback failed, not recovered", 210, 9900),
    "D5": ("recovered, then deployed and observed", 515, 25255),
    "D6": ("delivered, not deployed", 20, 210),
    "D7": ("deployed, not verified", 320, 15360),
    "D8a": ("not recovered", 220, 10320),
    "D8b": ("recovered", 120, 5260),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(version):
    return hashlib.sha256(json.dumps([version, VERSIONS[version]], sort_keys=True).encode()).hexdigest()


def create_target(path, store=("v1",)):
    db = sqlite3.connect(path)
    with db:
        db.executescript("""
            CREATE TABLE routing (id INTEGER PRIMARY KEY CHECK (id = 1), prior TEXT NOT NULL,
                                  candidate TEXT, weight INTEGER NOT NULL);
            CREATE TABLE artifacts (version TEXT PRIMARY KEY, digest TEXT NOT NULL);
            CREATE TABLE meta (id INTEGER PRIMARY KEY CHECK (id = 1), schema_version INTEGER NOT NULL);
            CREATE TABLE orders (id INTEGER PRIMARY KEY, amount INTEGER NOT NULL);
            INSERT INTO routing VALUES (1, 'v1', NULL, 0);
            INSERT INTO meta VALUES (1, 1);
        """)
        db.executemany("INSERT INTO orders VALUES (?, ?)", [(i, i) for i in range(1, SEED + 1)])
        db.executemany("INSERT INTO artifacts VALUES (?, ?)", [(v, digest(v)) for v in store])
    db.close()


def readback(path):
    """Independent readback: its own connection, no state shared with the steps."""
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        prior, candidate, weight = db.execute("SELECT prior, candidate, weight FROM routing").fetchone()
        schema = db.execute("SELECT schema_version FROM meta").fetchone()[0]
        column = "amount_cents" if schema == 3 else "amount"
        rows, total = db.execute(f"SELECT COUNT(*), COALESCE(SUM({column}), 0) FROM orders").fetchone()
        corrupt = db.execute(f"SELECT COUNT(*) FROM orders WHERE {column} != id % 1000").fetchone()[0]
        store = dict(db.execute("SELECT version, digest FROM artifacts"))
        return dict(prior=prior, candidate=candidate, weight=weight, schema=schema, rows=rows, sum=total,
                    corrupt=corrupt, store=store)
    finally:
        db.close()


class Run:
    def __init__(self, path, defect=None):
        self.path, self.defect = path, defect
        self.stage_no = 0
        self.stages = []
        self.jobs = {}
        self.actions = []

    # ------------------------------------------------------------- steps
    def migrate(self, kind):
        db = sqlite3.connect(self.path)
        with db:
            if kind == "expand":
                db.execute("ALTER TABLE orders ADD COLUMN currency TEXT NOT NULL DEFAULT 'USD'")
                db.execute("UPDATE meta SET schema_version = 2")
            else:
                db.execute("ALTER TABLE orders RENAME COLUMN amount TO amount_cents")
                db.execute("UPDATE meta SET schema_version = 3")
        db.close()
        self.actions.append(f"migrate {kind}")

    def deliver(self, version):
        db = sqlite3.connect(self.path)
        with db:
            db.execute("INSERT OR REPLACE INTO artifacts VALUES (?, ?)", (version, digest(version)))
        db.close()
        self.actions.append(f"deliver {version}")

    def set_route(self, candidate, weight, path=None):
        db = sqlite3.connect(path or self.path)
        with db:
            db.execute("UPDATE routing SET candidate = ?, weight = ?", (candidate, weight))
        db.close()
        self.actions.append(f"route {candidate} {weight}%")
        return 0

    def rollback(self):
        """Fire-and-forget: records the request and exits 0 whether or not the route changed."""
        db = sqlite3.connect(self.path)
        with db:
            prior = db.execute("SELECT prior FROM routing").fetchone()[0]
            present = db.execute("SELECT 1 FROM artifacts WHERE version = ?", (prior,)).fetchone()
            if present:
                db.execute("UPDATE routing SET weight = 0")
        db.close()
        self.actions.append("rollback requested" + ("" if present else " (prior artifact missing)"))
        return 0

    def snapshot(self):
        self.snap = self.path + ".snapshot"
        src, dst = sqlite3.connect(self.path), sqlite3.connect(self.snap)
        src.backup(dst)
        src.close()
        dst.close()
        self.actions.append("snapshot")

    def restore(self):
        before = readback(self.path)
        snap = readback(self.snap)
        src, dst = sqlite3.connect(self.snap), sqlite3.connect(self.path)
        src.backup(dst)
        src.close()
        dst.close()
        self.lost_writes = (before["rows"] - before["corrupt"]) - snap["rows"]
        self.actions.append("restore snapshot")

    # ------------------------------------------------------------- traffic
    def stage(self, drop=()):
        self.stage_no += 1
        db = sqlite3.connect(self.path)
        prior, candidate, weight = db.execute("SELECT prior, candidate, weight FROM routing").fetchone()
        observations = []
        for k in range(1, REQUESTS + 1):
            version = candidate if candidate and (k - 1) % 10 < weight // 10 else prior
            spec = VERSIONS[version]
            ok = True
            try:
                with db:
                    if spec["fault"] and k % spec["fault"] == 1:
                        raise RuntimeError("request failed")
                    amount = k + 1 if spec["corrupt"] else k
                    db.execute(f"INSERT INTO orders (id, {spec['column']}) VALUES (?, ?)",
                               (self.stage_no * 1000 + k, amount))
            except (sqlite3.Error, RuntimeError):
                ok = False
            if k not in drop:
                observations.append((k, version, ok))
        db.close()
        back = readback(self.path)
        errors = sum(not ok for _, _, ok in observations)
        candidate_errors = sum(not ok for _, v, ok in observations if v == candidate and weight)
        observed = len(observations)
        if self.defect == "missing_as_zero":
            observed = REQUESTS
        gate_errors = candidate_errors if self.defect == "gate_candidate_only" else errors
        corrupt = 0 if self.defect == "no_integrity" else back["corrupt"]
        result = dict(weight=weight, candidate=candidate if weight else None, observed=len(observations),
                      candidate_requests=sum(v == candidate for _, v, _ in observations) if weight else 0,
                      errors=errors, candidate_errors=candidate_errors, corrupt=back["corrupt"],
                      complete=observed == REQUESTS, healthy=gate_errors == 0, intact=corrupt == 0)
        result["passed"] = result["complete"] and result["healthy"] and result["intact"]
        self.stages.append(result)
        return result

    def rollout(self, candidate, drop_at_full=()):
        """Progressive rollout. Returns 'deployed', 'hold' or 'halt'."""
        self.jobs["deploy"] = 0
        for weight in STAGES:
            self.set_route(candidate, weight)
            result = self.stage(drop_at_full if weight == 100 else ())
            if not result["passed"]:
                self.halted_at = weight
                self.jobs["deploy"] = 1
                # Missing observations hold the rollout; errors or integrity failures halt it.
                return "hold" if result["healthy"] and result["intact"] else "halt"
        return "deployed"

    def recovered(self):
        verify = self.stage()
        back = readback(self.path)
        if self.defect == "route_only_recovery":
            return back["weight"] == 0
        return back["weight"] == 0 and verify["passed"] and back["corrupt"] == 0


def scenario(case, path, defect=None):
    store = ("v2-faulty",) if case == "D4" else ("v1",)
    create_target(path, store)
    run = Run(path, defect)
    outcome = dict(case=case, built=True)
    intended = {"D3": "v2-contract", "D2": "v2-faulty", "D4": "v2-faulty", "D5": "v2.1",
                "D8a": "v2-corrupting", "D8b": "v2-corrupting"}.get(case, "v2")
    run.migrate("contract" if case == "D3" else "expand")
    if case != "D4":
        run.deliver(intended if case != "D5" else "v2-faulty")
    result = None
    if case == "D6":
        other = path + ".other"
        create_target(other)
        run.jobs["deploy"] = run.set_route(intended, 100, path=other)
    else:
        if case == "D8b":
            run.snapshot()
        first = "v2-faulty" if case == "D5" else intended
        result = run.rollout(first, drop_at_full=(100,) if case == "D7" else ())
        if result == "halt":
            run.jobs["rollback"] = run.rollback()
            if case == "D8b":
                run.restore()
            outcome["recovered"] = run.recovered()
            if case == "D5" and outcome["recovered"]:
                run.deliver("v2.1")
                result = run.rollout("v2.1")
    back = readback(path)
    deployed = back["candidate"] == intended and back["weight"] == 100 and intended in back["store"]
    observed = result == "deployed"
    outcome.update(delivered=intended in back["store"], deployed=deployed, observed=observed and deployed)
    if defect == "trust_exit_status":
        if "rollback" in run.jobs:
            outcome["recovered"] = run.jobs["rollback"] == 0
        elif all(v == 0 for v in run.jobs.values()):
            outcome["deployed"] = outcome["observed"] = True
    if "recovered" in outcome and case != "D5":
        if outcome["recovered"]:
            text = "recovered"
        elif back["weight"] != 0:
            text = "rollback failed, not recovered"
        else:
            text = "not recovered"
    elif case == "D5":
        text = ("recovered, then " if outcome["recovered"] else "not recovered, then ") + (
            "deployed and observed" if outcome["observed"] else "not deployed")
    elif outcome["deployed"]:
        text = "deployed and observed" if outcome["observed"] else "deployed, not verified"
    else:
        text = "delivered, not deployed" if outcome["delivered"] else "not delivered"
    outcome.update(disposition=text, halted_at=getattr(run, "halted_at", None), jobs=run.jobs,
                   readback={k: back[k] for k in ("prior", "candidate", "weight", "schema", "rows", "sum",
                                                  "corrupt")},
                   stages=run.stages, actions=run.actions)
    if hasattr(run, "lost_writes"):
        outcome["lost_legitimate_writes"] = run.lost_writes
    return outcome


def run_all(defect=None):
    rows = []
    with tempfile.TemporaryDirectory(prefix="deploy-recovery-") as root:
        for case in REGISTERED:
            rows.append(scenario(case, os.path.join(root, f"{case}.db"), defect))
    return rows


def deviations(rows):
    found = []
    for r in rows:
        got = (r["disposition"], r["readback"]["rows"], r["readback"]["sum"])
        if got != REGISTERED[r["case"]]:
            found.append(f"{r['case']}: {got}, registered {REGISTERED[r['case']]}")
    return found


def main(argv):
    require(not argv or argv[0] in DEFECTS, f"usage: deployment_recovery.py [{'|'.join(DEFECTS)}]")
    rows = run_all(argv[0] if argv else None)
    found = deviations(rows)
    print(json.dumps(dict(
        experiment="R10 deployment, operational acceptance and verified recovery (local SQLite fixture)",
        scope="constructed versions, faults and arrivals; real local SQLite state and transactions; "
              "no network, service, secret or platform; recovery counted in actions, not measured time",
        defect=argv[0] if argv else None, rows=rows, deviations=found), indent=1, sort_keys=True))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
