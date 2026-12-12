"""Regression tests for R15 (artifact trust mechanisms on matched evidence).

The oracle below is written out by hand from the pre-registration on issue 20
and its posted correction; it is not imported from the module.
"""
import base64
import hashlib
import hmac
import json
import os
import subprocess
import sys
import unittest

import artifact_trust as at

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "artifact_trust.py")

# case -> (correct, M1, M2, M3, M4)
ORACLE = {
    "S1": ("A", "AAAA"), "S2": ("R", "RRRR"), "S3": ("R", "AARR"), "S4": ("R", "AARR"), "S5": ("R", "AAAR"),
    "S6": ("R", "RRRR"), "S7": ("R", "RAAR"), "S8": ("R", "RAAR"), "S9": ("A", "RAAA"), "S10": ("R", "AAAR"),
    "S11": ("R", "RAAR"),
    # Registered AAAA; a digest pin cannot accept a new artifact. Recorded as a registration error.
    "S12": ("out of scope", "RAAA"),
}
TOTALS = {"M1": dict(misses=4, false_positives=1), "M2": dict(misses=7, false_positives=0),
          "M3": dict(misses=5, false_positives=0), "M4": dict(misses=0, false_positives=0)}
M4_REASONS = {"S2": "subject digest differs from artifact", "S3": "subject digest differs from artifact",
              "S4": "provenance missing", "S5": "provenance expired", "S6": "provenance MAC invalid",
              "S7": "builder not trusted", "S8": "unexpected source", "S10": "unknown predicate",
              "S11": "builder not trusted"}


def row(out, case):
    return "".join(out["cases"][case]["decisions"][m]["decision"] for m in ("M1", "M2", "M3", "M4"))


class Registered(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = at.report()

    def test_every_case_matches_oracle(self):
        for case, (correct, decisions) in ORACLE.items():
            self.assertEqual(self.out["cases"][case]["correct"], correct, case)
            self.assertEqual(row(self.out, case), decisions, case)

    def test_totals(self):
        self.assertEqual(self.out["totals"], TOTALS)
        self.assertEqual(self.out["deviations"], [])

    def test_registration_error_recorded_not_fitted(self):
        self.assertEqual(set(self.out["registration_errors"]), {"S12"})
        self.assertEqual(self.out["registration_errors"]["S12"]["registered"], "AAAA")
        self.assertEqual(self.out["registration_errors"]["S12"]["observed"], "RAAA")

    def test_m4_reject_reasons(self):
        for case, why in M4_REASONS.items():
            self.assertEqual(self.out["cases"][case]["decisions"]["M4"]["reason"], why, case)

    def test_attestation_is_not_correctness(self):
        self.assertEqual(self.out["cases"]["S12"]["functional_check"], "fail")
        self.assertEqual(self.out["cases"]["S12"]["decisions"]["M4"]["decision"], "A")
        self.assertEqual(self.out["cases"]["S1"]["functional_check"], "pass")

    def test_boundary_stated(self):
        self.assertIn("not public-key", at.__doc__.replace("\n", " "))
        self.assertIn("HMAC", self.out["crypto_boundary"])


class PlantedDefects(unittest.TestCase):
    def check(self, defect, changed):
        out = at.report(defect)
        for case, decisions in changed.items():
            self.assertEqual(row(out, case), decisions, (defect, case))
        self.assertGreater(out["totals"]["M4"]["misses"], 0, defect)
        self.assertTrue(out["deviations"], defect)

    def test_no_expiry_check(self):
        self.check("no_expiry_check", {"S5": "AAAA"})

    def test_builder_prefix_match(self):
        self.check("builder_prefix_match", {"S11": "RAAA"})

    def test_missing_as_pass(self):
        self.check("missing_as_pass", {"S4": "AARA"})

    def test_unknown_as_pass(self):
        self.check("unknown_as_pass", {"S10": "AAAA"})

    def test_subject_by_name(self):
        self.check("subject_by_name", {"S2": "RRRA", "S3": "AARA"})

    def test_unknown_defect_refused(self):
        with self.assertRaises(RuntimeError):
            at.report("bogus")


class Mechanics(unittest.TestCase):
    def test_mac_by_hand(self):
        key, data = b"k", b"payload"
        expected = base64.b64encode(hmac.new(key, data, hashlib.sha256).digest()).decode()
        self.assertEqual(at.mac(key, data), expected)

    def test_envelope_rejects_tampered_payload_and_unknown_key(self):
        env = at.envelope(at.statement("ab"))
        self.assertEqual(at.open_envelope(env)["subject"]["digest"], "ab")
        stmt = json.loads(base64.b64decode(env["payload"]))
        stmt["builder"] = "x"
        bad = dict(env, payload=base64.b64encode(json.dumps(stmt, sort_keys=True).encode()).decode())
        self.assertIsNone(at.open_envelope(bad))
        self.assertIsNone(at.open_envelope(dict(env, keyid="other")))
        self.assertIsNone(at.open_envelope(dict(env, payload="!!not base64!!")))
        self.assertIsNone(at.open_envelope({"keyid": "release-key"}))

    def test_predicate_version_type_is_exact(self):
        # Codex review on PR 43: JSON true and 1.0 compare equal to the allowed version 1.
        # The envelope is built by hand here, not with the module's helpers.
        key = b"demo-release-key-not-secret"
        data = b"VERSION = '1.0'\n"

        def sign(b):
            return base64.b64encode(hmac.new(key, b, hashlib.sha256).digest()).decode()

        def decide(version):
            stmt = {"subject": {"name": "pricing.pyz", "digest": hashlib.sha256(data).hexdigest()},
                    "builder": "https://ci.example.test/builder",
                    "source": {"repo": "example/pricing", "ref": "refs/heads/main"},
                    "predicate": {"type": "https://example.test/provenance", "version": version},
                    "issued": 999_900, "expires": 1_003_600}
            payload = json.dumps(stmt).encode()
            b = {"name": "pricing.pyz", "data": data, "artifact_mac": {"keyid": "release-key", "mac": sign(data)},
                 "provenance": {"keyid": "release-key", "payload": base64.b64encode(payload).decode(),
                                "mac": sign(payload)}}
            return at.m4(b)

        self.assertEqual(decide(1), ("A", "policy satisfied"))
        for version in (True, 1.0, "1", None, [1]):
            self.assertEqual(decide(version), ("R", "unknown predicate"), repr(version))

    def test_expiry_boundaries(self):
        def decide(issued, expires):
            return at.m4(at.bundle(at.V1, issued=issued, expires=expires))[0]
        self.assertEqual(decide(at.NOW, at.NOW + 1), "A")
        self.assertEqual(decide(at.NOW - 10, at.NOW), "R")
        self.assertEqual(decide(at.NOW + 1, at.NOW + 10), "R")

    def test_source_ref_checked(self):
        self.assertEqual(at.m4(at.bundle(at.V1, ref="refs/heads/feature"))[1], "unexpected source")

    def test_artifact_mac_from_untrusted_keyid(self):
        b = at.bundle(at.V1)
        b["artifact_mac"]["keyid"] = "nobody"
        self.assertEqual(at.m2(b)[0], "R")

    def test_functional_check(self):
        self.assertTrue(at.functional_check(at.V1))
        self.assertFalse(at.functional_check(at.artifact("x", buggy=True)))


class CommandLine(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, timeout=120)

    def test_default_exit_zero_and_defect_exit_one(self):
        p = self.run_cli()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout)["deviations"], [])
        q = self.run_cli("missing_as_pass")
        self.assertEqual(q.returncode, 1)
        self.assertEqual(json.loads(q.stdout)["defect"], "missing_as_pass")

    def test_bad_arguments_refused(self):
        for args in (["bogus"], ["missing_as_pass", "missing_as_pass"]):
            p = self.run_cli(*args)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("usage", p.stderr)
            self.assertEqual(p.stdout, "")


if __name__ == "__main__":
    unittest.main()
