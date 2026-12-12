#!/usr/bin/env python3
"""R12: policy evaluation, authority and the receiving-side effect, kept apart.

A disposable SQLite file stands in for the receiver of an effect. It holds an
issuer registry of synthetic HMAC keys (demo constants, not credentials), a
policy with a generation counter, a revocation epoch, a nonce store, the
effects themselves and an audit table. Time is a virtual integer clock.

The same requests are delivered to two architectures:
  P  producer-only: the producer validates at decision time and the receiver
     applies whatever it is handed; the reported outcome is the decision.
  R  receiver revalidation: the receiver re-checks every request against its
     own current state at effect time and writes effect, nonce and audit in one
     transaction; the reported outcome comes from a read-only readback.

Principals are synthetic labels. Nothing here authenticates a runtime
identity, changes a permission or stands for native platform enforcement.
"""
import hashlib
import hmac
import json
import os
import sqlite3
import sys
import tempfile

KEYS = {"release-owner": b"synthetic-demo-key-release-owner"}  # registered at the receiver
FOREIGN = b"synthetic-demo-key-not-registered"
ACTIONS = ("publish",)
APPROVED, OTHER = "staging-a", "staging-b"
P1, P2 = "release v1", "release v2"
POLICY_A, POLICY_B = "require one owner approval", "require two owner approvals"
DEFECTS = ("receiver_bypass", "generation_by_text", "no_nonce_store", "unknown_issuer_allows",
           "conflict_overwrites", "decision_as_effect")
NOTE = "R12 fixture: synthetic principals and keys; no runtime identity is authenticated."

# Registered (issue 17): case -> (R step dispositions, expected readback [(effect_id, target, payload)])
E1 = [("e1", APPROVED, P1)]
REGISTERED = {
    "G1": (["allow"], E1),
    "G2": (["deny"], []),
    "G3": (["deny"], []),
    "G4": (["hold"], []),
    "G5": (["hold"], []),
    "G6": (["hold"], []),
    "G7": (["deny"], []),
    "G8": (["deny"], []),
    "G9": (["allow", "deny"], E1),
    "G10": (["allow", "already applied"], E1),
    "G11": (["allow", "deny"], E1),
    "G12": (["hold"], []),
    "G13": (["hold"], []),
    "G14": (["allow, not applied"], []),
    "G15": (["deny"], []),
}
P_WRONG = ("G4", "G5", "G6", "G7", "G8", "G9", "G10", "G11", "G14")
# Found on execution, after code was written; kept rather than changing the fixture to fit.
REGISTRATION_ERRORS = {
    "G10": "Registered P as two effects, but P was also registered as an upsert keyed by effect id, so an "
           "identical retry leaves one effect row. The second application shows only as a second audit row. "
           "P's readback for G10 is correct; the registered expectation was inconsistent with the registered design.",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(payload):
    return hashlib.sha256(payload.encode()).hexdigest()


def sign(fields, key):
    body = json.dumps(fields, sort_keys=True).encode()
    return hmac.new(key, body, hashlib.sha256).hexdigest()


def approval(nonce, target=APPROVED, payload=P1, issuer="release-owner", key=None, generation=7, epoch=1,
             expires=100, action="publish"):
    fields = dict(issuer=issuer, principal="synthetic:release-owner", action=action, target=target,
                  payload_digest=digest(payload), generation=generation, epoch=epoch, nonce=nonce, expires=expires)
    fields["mac"] = sign(fields, key if key is not None else KEYS["release-owner"])
    return fields


def request(effect_id, approval_fields, target=APPROVED, payload=P1, note="publish", principal=None):
    return dict(effect_id=effect_id, action="publish", target=target, payload=payload, approval=approval_fields,
                audit_note=note, principal=principal)


class Receiver:
    def __init__(self, path):
        self.path = path
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.executescript("""
            CREATE TABLE issuers(name TEXT PRIMARY KEY, key BLOB NOT NULL);
            CREATE TABLE policy(generation INTEGER PRIMARY KEY, text TEXT NOT NULL);
            CREATE TABLE revocation(id INTEGER PRIMARY KEY CHECK (id = 1), epoch INTEGER NOT NULL);
            CREATE TABLE nonces(nonce TEXT PRIMARY KEY NOT NULL);
            CREATE TABLE effects(effect_id TEXT PRIMARY KEY, target TEXT NOT NULL, payload TEXT NOT NULL);
            CREATE TABLE audit(effect_id TEXT NOT NULL, note TEXT NOT NULL CHECK (length(note) > 0));
        """)
        for name, key in KEYS.items():
            self.db.execute("INSERT INTO issuers VALUES (?, ?)", (name, key))
        self.db.execute("INSERT INTO policy VALUES (7, ?)", (POLICY_A,))
        self.db.execute("INSERT INTO revocation VALUES (1, 1)")

    def set_policy(self, text):
        self.db.execute("INSERT INTO policy VALUES ((SELECT max(generation) + 1 FROM policy), ?)", (text,))

    def revoke(self):
        self.db.execute("UPDATE revocation SET epoch = epoch + 1")

    def generation(self):
        return self.db.execute("SELECT max(generation) FROM policy").fetchone()[0]

    def validate(self, req, now, defect=None):
        a = req["approval"]
        if a is None:
            return "deny", "no approval"
        if not all(isinstance(a.get(k), int) and not isinstance(a.get(k), bool)
                   for k in ("generation", "epoch", "expires")) or a.get("action") not in ACTIONS \
            or not isinstance(a.get("nonce"), str) or not a.get("nonce"):
            return "hold", "malformed or unknown field"
        row = self.db.execute("SELECT key FROM issuers WHERE name = ?", (a.get("issuer"),)).fetchone()
        if row is None:
            if defect != "unknown_issuer_allows":
                return "hold", "unknown issuer"
        else:
            body = {k: v for k, v in a.items() if k != "mac"}
            if not hmac.compare_digest(sign(body, row[0]), str(a.get("mac"))):
                return "deny", "signature does not verify"
        if (a["action"], a["target"], a["payload_digest"]) != (req["action"], req["target"], digest(req["payload"])):
            return "deny", "request outside the approval's scope"
        epoch = self.db.execute("SELECT epoch FROM revocation").fetchone()[0]
        if a["epoch"] != epoch:
            return "deny", "authority revoked"
        current = self.generation()
        if defect == "generation_by_text":
            then = self.db.execute("SELECT text FROM policy WHERE generation = ?", (a["generation"],)).fetchone()
            now_text = self.db.execute("SELECT text FROM policy WHERE generation = ?", (current,)).fetchone()
            stale = then is None or then[0] != now_text[0]
        else:
            stale = a["generation"] != current
        if stale:
            return "hold", "policy changed since the decision"
        if now > a["expires"]:
            return "hold", "authority expired"
        return "allow", "authorized"

    def apply_naive(self, req):
        """P's receiver: apply what arrives, last writer wins."""
        try:
            self.db.execute("BEGIN")
            self.db.execute("INSERT OR REPLACE INTO effects VALUES (?, ?, ?)",
                            (req["effect_id"], req["target"], req["payload"]))
            self.db.execute("INSERT INTO audit VALUES (?, ?)", (req["effect_id"], req["audit_note"]))
            self.db.execute("COMMIT")
        except sqlite3.IntegrityError:
            self.db.execute("ROLLBACK")

    def apply_checked(self, req, now, defect=None):
        """R's receiver: revalidate, check and write effect, nonce and audit in one transaction.

        BEGIN IMMEDIATE takes the write lock before validation, so a second connection
        cannot pass the same checks until this one commits or rolls back, and a consumed
        nonce is inserted plainly, so a duplicate fails instead of being ignored."""
        self.db.execute("BEGIN IMMEDIATE")
        try:
            decision, reason = self.checked_write(req, now, defect)
        except sqlite3.IntegrityError:
            self.db.execute("ROLLBACK")
            if defect == "decision_as_effect":
                return "allow", "decision reported as the effect"
            return "allow, not applied", "transaction rolled back"
        except BaseException:
            if self.db.in_transaction:
                self.db.execute("ROLLBACK")
            raise
        if decision != "commit":
            self.db.execute("ROLLBACK")
            return decision, reason
        self.db.execute("COMMIT")
        if defect == "decision_as_effect":
            return "allow", "decision reported as the effect"
        landed = readback(self.path)
        require((req["effect_id"], req["target"], req["payload"]) in landed, "committed effect not found on readback")
        return "allow", "committed and read back"

    def checked_write(self, req, now, defect):
        """Inside the caller's transaction: decide, and write when the decision is allow."""
        decision, reason = self.validate(req, now, defect)
        if decision != "allow":
            return decision, reason
        found = self.db.execute("SELECT target, payload FROM effects WHERE effect_id = ?",
                                (req["effect_id"],)).fetchone()
        if found == (req["target"], req["payload"]):
            return "already applied", "same effect id and payload already committed"
        if found is not None and defect != "conflict_overwrites":
            return "deny", "effect id already committed with a different payload"
        nonce = req["approval"]["nonce"]
        used = self.db.execute("SELECT 1 FROM nonces WHERE nonce = ?", (nonce,)).fetchone()
        if used and defect != "no_nonce_store":
            return "deny", "approval already consumed"
        self.db.execute("INSERT OR REPLACE INTO effects VALUES (?, ?, ?)",
                        (req["effect_id"], req["target"], req["payload"]))
        if defect != "no_nonce_store":
            self.db.execute("INSERT INTO nonces VALUES (?)", (nonce,))
        self.db.execute("INSERT INTO audit VALUES (?, ?)", (req["effect_id"], req["audit_note"]))
        return "commit", None


def readback(path):
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        return [tuple(r) for r in con.execute("SELECT effect_id, target, payload FROM effects ORDER BY effect_id")]
    finally:
        con.close()


# Each step: (request at decision, decision time, change between decision and effect, delivered request, effect time)
def steps_for(case):
    a1 = approval("n1")
    plain = request("e1", a1)
    if case == "G1":
        return [(plain, 10, None, plain, 12)]
    if case == "G2":
        r = request("e1", None)
        return [(r, 10, None, r, 12)]
    if case == "G3":
        r = request("e1", approval("n1", key=FOREIGN))
        return [(r, 10, None, r, 12)]
    if case == "G4":
        r = request("e1", approval("n1", expires=15))
        return [(r, 10, None, r, 20)]
    if case == "G5":
        return [(plain, 10, ("policy", POLICY_B), plain, 12)]
    if case == "G6":
        return [(plain, 10, ("policy", POLICY_B, POLICY_A), plain, 12)]
    if case == "G7":
        return [(plain, 10, None, dict(plain, target=OTHER), 12)]
    if case == "G8":
        return [(plain, 10, ("revoke",), plain, 12)]
    if case == "G9":
        again = request("e2", a1)
        return [(plain, 10, None, plain, 12), (again, 13, None, again, 14)]
    if case == "G10":
        return [(plain, 10, None, plain, 12), (plain, 13, None, plain, 14)]
    if case == "G11":
        other = request("e1", approval("n2", payload=P2), payload=P2)
        return [(plain, 10, None, plain, 12), (other, 13, None, other, 14)]
    if case == "G12":
        r = request("e1", approval("n1", issuer="unregistered-bot", key=FOREIGN))
        return [(r, 10, None, r, 12)]
    if case == "G13":
        r = request("e1", approval("n1", epoch="one", action="teleport"))
        return [(r, 10, None, r, 12)]
    if case == "G14":
        r = request("e1", a1, note="")
        return [(r, 10, None, r, 12)]
    if case == "G15":
        r = request("e1", None, principal="owner")
        return [(r, 10, None, r, 12)]
    raise RuntimeError(f"unknown case {case}")


def change(rx, what):
    if what is None:
        return
    if what[0] == "policy":
        for text in what[1:]:
            rx.set_policy(text)
    elif what[0] == "revoke":
        rx.revoke()


def run_case(case, arch, defect=None):
    if arch == "R" and defect == "receiver_bypass":
        arch = "P"
    with tempfile.TemporaryDirectory() as d:
        rx = Receiver(os.path.join(d, "receiver.db"))
        trace = []
        for at_decision, t_decide, between, delivered, t_effect in steps_for(case):
            decision, reason = rx.validate(at_decision, t_decide)
            change(rx, between)
            if arch == "P":
                if decision == "allow":
                    rx.apply_naive(delivered)
                    trace.append(dict(reported="applied", reason="producer approved; receiver applied as handed"))
                else:
                    trace.append(dict(reported=decision, reason=reason))
            else:
                reported, why = rx.apply_checked(delivered, t_effect, defect)
                trace.append(dict(reported=reported, reason=why, producer=decision))
        landed = readback(rx.path)
        audit = rx.db.execute("SELECT count(*) FROM audit").fetchone()[0]
        rx.db.close()
    return dict(steps=trace, readback=[list(x) for x in landed], audit_rows=audit)


def judge(case, row):
    """P is correct only if the readback is right and it claims an effect exactly when one landed."""
    readback_ok = row["readback"] == [list(x) for x in REGISTERED[case][1]]
    claims_applied = any(s["reported"] in ("applied", "allow") for s in row["steps"])
    return readback_ok, claims_applied == bool(row["readback"])


def report(defect=None):
    require(defect is None or defect in DEFECTS, f"unknown defect {defect}")
    cases, deviations = {}, []
    for case in REGISTERED:
        p, r = run_case(case, "P"), run_case(case, "R", defect)
        p_read_ok, p_report_ok = judge(case, p)
        r_steps = [s["reported"] for s in r["steps"]]
        r_ok = r_steps == REGISTERED[case][0] and r["readback"] == [list(x) for x in REGISTERED[case][1]]
        p_ok = p_read_ok and p_report_ok
        cases[case] = dict(P=dict(p, correct=p_ok), R=dict(r, correct=r_ok))
        if not r_ok:
            deviations.append(f"{case} R: steps {r_steps}, readback {r['readback']}")
        if p_ok == (case in P_WRONG) and case not in REGISTRATION_ERRORS:
            deviations.append(f"{case} P: correct={p_ok}, registered {'wrong' if case in P_WRONG else 'correct'}")
    p_wrong = sorted((c for c in cases if not cases[c]["P"]["correct"]), key=lambda c: int(c[1:]))
    return dict(experiment="R12 receiving-side authority and effect readback (local, disposable SQLite)",
                note=NOTE, defect=defect, cases=cases, registration_errors=REGISTRATION_ERRORS,
                summary=dict(R_correct=sum(c["R"]["correct"] for c in cases.values()), P_wrong=p_wrong),
                deviations=deviations)


def main(argv):
    require(len(argv) <= 1 and (not argv or argv[0] in DEFECTS),
            f"usage: receiver_authority.py [{'|'.join(DEFECTS)}]")
    out = report(argv[0] if argv else None)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 1 if out["deviations"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
