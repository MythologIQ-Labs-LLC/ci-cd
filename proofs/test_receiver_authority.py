"""Regression tests for R12 (receiving-side authority and effect readback).

The oracle below is written out by hand from the pre-registration on issue 17;
it is not imported from the module.
"""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest

import receiver_authority as ra

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "receiver_authority.py")

ONE = [["e1", "staging-a", "release v1"]]
ORACLE = {
    "G1": (["allow"], ONE),
    "G2": (["deny"], []),
    "G3": (["deny"], []),
    "G4": (["hold"], []),
    "G5": (["hold"], []),
    "G6": (["hold"], []),
    "G7": (["deny"], []),
    "G8": (["deny"], []),
    "G9": (["allow", "deny"], ONE),
    "G10": (["allow", "already applied"], ONE),
    "G11": (["allow", "deny"], ONE),
    "G12": (["hold"], []),
    "G13": (["hold"], []),
    "G14": (["allow, not applied"], []),
    "G15": (["deny"], []),
}
# Producer-only readbacks, worked by hand from the same requests.
P_READBACK = {
    "G4": ONE, "G5": ONE, "G6": ONE, "G8": ONE,
    "G7": [["e1", "staging-b", "release v1"]],
    "G9": ONE + [["e2", "staging-a", "release v1"]],
    "G10": ONE,
    "G11": [["e1", "staging-a", "release v2"]],
    "G14": [],
}
FLIPS = {
    "receiver_bypass": {"G1", "G4", "G5", "G6", "G7", "G8", "G9", "G10", "G11", "G14"},
    "generation_by_text": {"G6"},
    "no_nonce_store": {"G9"},
    "unknown_issuer_allows": {"G12"},
    "conflict_overwrites": {"G11"},
    "decision_as_effect": {"G14"},
}


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, check=False)
    return p.returncode, p.stdout, p.stderr


class Oracle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = ra.report()

    def test_registration_equals_the_hand_oracle(self):
        self.assertEqual({k: (v[0], [list(x) for x in v[1]]) for k, v in ra.REGISTERED.items()}, ORACLE)

    def test_receiver_matches_every_case(self):
        for case, (steps, landed) in ORACLE.items():
            r = self.out["cases"][case]["R"]
            self.assertEqual([s["reported"] for s in r["steps"]], steps, case)
            self.assertEqual(r["readback"], landed, case)

    def test_producer_only_readbacks(self):
        for case, landed in P_READBACK.items():
            self.assertEqual(self.out["cases"][case]["P"]["readback"], landed, case)
        for case in ("G1", "G2", "G3", "G12", "G13", "G15"):
            self.assertEqual(self.out["cases"][case]["P"]["readback"], ORACLE[case][1], case)

    def test_summary_and_the_recorded_registration_error(self):
        self.assertEqual(self.out["summary"], dict(R_correct=15, P_wrong=["G4", "G5", "G6", "G7", "G8", "G9", "G11",
                                                                         "G14"]))
        self.assertEqual(set(self.out["registration_errors"]), {"G10"})
        self.assertEqual(self.out["cases"]["G10"]["P"]["audit_rows"], 2)
        self.assertEqual(self.out["cases"]["G10"]["R"]["audit_rows"], 1)
        self.assertEqual(self.out["deviations"], [])

    def test_g14_producer_claims_an_effect_that_is_absent(self):
        p = self.out["cases"]["G14"]["P"]
        self.assertEqual([s["reported"] for s in p["steps"]], ["applied"])
        self.assertEqual(p["readback"], [])
        self.assertFalse(p["correct"])


class Receiver(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.rx = ra.Receiver(os.path.join(self.tmp.name, "r.db"))

    def tearDown(self):
        self.rx.db.close()
        self.tmp.cleanup()

    def test_expiry_boundary_is_inclusive(self):
        req = ra.request("e1", ra.approval("n1", expires=15))
        self.assertEqual(self.rx.validate(req, 15)[0], "allow")
        self.assertEqual(self.rx.validate(req, 16)[0], "hold")

    def test_tampered_fields_fail_the_signature(self):
        a = ra.approval("n1")
        for field, value in (("generation", 8), ("expires", 999), ("target", "staging-b"), ("nonce", "n9")):
            req = ra.request("e1", dict(a, **{field: value}))
            self.assertEqual(self.rx.validate(req, 12), ("deny", "signature does not verify"), field)

    def test_payload_outside_scope_is_denied(self):
        req = ra.request("e1", ra.approval("n1"), payload="release v2")
        self.assertEqual(self.rx.validate(req, 12), ("deny", "request outside the approval's scope"))

    def test_boolean_is_not_an_integer_field(self):
        req = ra.request("e1", ra.approval("n1", epoch=True))
        self.assertEqual(self.rx.validate(req, 12)[0], "hold")

    def test_each_malformed_field_holds(self):
        for kw in (dict(generation="7"), dict(epoch=None), dict(expires=1.5), dict(action="teleport"),
                   dict(nonce=None), dict(nonce=""), dict(nonce=5)):
            req = ra.request("e1", ra.approval(kw.pop("nonce", "n1"), **kw))
            self.assertEqual(self.rx.validate(req, 12), ("hold", "malformed or unknown field"), kw)

    def test_signed_null_nonce_cannot_be_replayed(self):
        # Codex review on PR 39: a signed approval with a null nonce allowed replay.
        a = ra.approval(None)
        for effect in ("e1", "e2"):
            self.assertEqual(self.rx.apply_checked(ra.request(effect, a), 12)[0], "hold", effect)
        self.assertEqual(ra.readback(self.rx.path), [])

    def test_revocation_is_checked_before_staleness(self):
        self.rx.revoke()
        self.rx.set_policy(ra.POLICY_B)
        self.assertEqual(self.rx.validate(ra.request("e1", ra.approval("n1")), 12)[1], "authority revoked")

    def test_fresh_approval_under_the_new_generation_is_allowed(self):
        self.rx.set_policy(ra.POLICY_B)
        req = ra.request("e1", ra.approval("n1", generation=8))
        self.assertEqual(self.rx.apply_checked(req, 12), ("allow", "committed and read back"))

    def test_distinct_authorized_effects_both_land(self):
        self.rx.apply_checked(ra.request("e1", ra.approval("n1")), 12)
        self.rx.apply_checked(ra.request("e2", ra.approval("n2")), 13)
        self.assertEqual(len(ra.readback(self.rx.path)), 2)

    def second_connection(self):
        # Another receiver process on the same database, which gives up at once on a held lock.
        other = ra.Receiver.__new__(ra.Receiver)
        other.path = self.rx.path
        other.db = sqlite3.connect(self.rx.path, isolation_level=None, timeout=0.05)
        self.addCleanup(other.db.close)
        return other

    def test_concurrent_delivery_cannot_replay_one_approval(self):
        # Codex review on PR 39: two connections could both pass the nonce check before
        # either wrote, and the second nonce insert was silently ignored.
        other, a = self.second_connection(), ra.approval("n1")
        first, second = ra.request("e1", a), ra.request("e2", a)
        outcomes, real = [], self.rx.db

        class Interleave:
            fired = False

            def __getattr__(self, name):
                return getattr(real, name)

            def execute(self, sql, *args):
                if not Interleave.fired and "INTO effects" in sql:
                    Interleave.fired = True  # first has passed every check; second arrives now
                    try:
                        outcomes.append(other.apply_checked(second, 12))
                    except sqlite3.OperationalError as exc:
                        outcomes.append(("busy", str(exc)))
                return real.execute(sql, *args)

        self.rx.db = Interleave()
        try:
            outcomes.insert(0, self.rx.apply_checked(first, 12))
        finally:
            self.rx.db = real
        if outcomes[1][0] == "busy":
            outcomes.append(other.apply_checked(second, 12))  # retried once the lock is free
        decisions = [o[0] for o in outcomes]
        self.assertEqual(decisions.count("allow"), 1, outcomes)
        self.assertEqual(outcomes[-1], ("deny", "approval already consumed"))
        self.assertEqual([e for e, _, _ in ra.readback(self.rx.path)], ["e1"])
        self.assertFalse(real.in_transaction)

    def test_duplicate_nonce_insert_fails_instead_of_being_ignored(self):
        self.rx.db.execute("INSERT INTO nonces VALUES ('n1')")
        req = ra.request("e1", ra.approval("n1"))
        self.assertEqual(self.rx.apply_checked(req, 12), ("deny", "approval already consumed"))
        self.assertEqual(ra.readback(self.rx.path), [])

    def test_readback_connection_is_read_only(self):
        con = sqlite3.connect(f"file:{self.rx.path}?mode=ro", uri=True)
        with self.assertRaises(sqlite3.OperationalError):
            con.execute("INSERT INTO effects VALUES ('x', 'y', 'z')")
        con.close()


class PlantedDefects(unittest.TestCase):
    def test_each_defect_is_caught_where_registered(self):
        for defect, where in FLIPS.items():
            out = ra.report(defect)
            self.assertEqual({d.split(" ")[0] for d in out["deviations"]}, where, defect)


class Cli(unittest.TestCase):
    def test_default_exits_zero(self):
        code, out, _ = run()
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["summary"]["R_correct"], 15)

    def test_defect_exits_one(self):
        code, out, _ = run("no_nonce_store")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out)["defect"], "no_nonce_store")

    def test_refuses_unknown_and_extra_arguments(self):
        for args in (("bogus",), ("no_nonce_store", "x")):
            code, out, err = run(*args)
            self.assertNotEqual(code, 0, args)
            self.assertEqual(out, "", args)
            self.assertIn("usage", err, args)


if __name__ == "__main__":
    unittest.main()
