#!/usr/bin/env python3
"""R15: what each artifact-trust mechanism actually checks, on the same evidence.

A producer builds a small artifact and an in-toto-style provenance statement
(subject digest, builder, source repository and ref, predicate type, issue and
expiry times) wrapped in a MAC envelope. Twelve cases vary the evidence. Four
consumer policies decide accept or reject on each, and are scored against a
hand-written correct decision.

Cryptographic boundary: HMAC-SHA256 with synthetic demo keys stands in for a
signature. HMAC is a symmetric MAC, not public-key signing; nothing here implies
production signing, key management or protocol assurance. No external code,
service or real key is used. Verified provenance states who built what from
where; it does not show that the artifact is correct (case S12).
"""
import base64
import hashlib
import hmac
import json
import sys

NOW = 1_000_000  # stipulated clock (seconds)
TRUSTED_KEYS = {"release-key": b"demo-release-key-not-secret"}
UNTRUSTED_KEYS = {"release-key": b"attacker-demo-key"}
TRUSTED_BUILDERS = {"https://ci.example.test/builder"}
EXPECTED_SOURCE = ("example/pricing", "refs/heads/main")
KNOWN_PREDICATES = {("https://example.test/provenance", 1)}
MECHANISMS = ("M1", "M2", "M3", "M4")
DEFECTS = ("no_expiry_check", "builder_prefix_match", "missing_as_pass", "unknown_as_pass", "subject_by_name")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def mac(key, payload):
    return base64.b64encode(hmac.new(key, payload, hashlib.sha256).digest()).decode()


def artifact(version, buggy=False):
    body = f"VERSION = {version!r}\n\ndef total(items):\n    return sum({'q + p' if buggy else 'q * p'} for q, p in items)\n"
    return body.encode()


def statement(subject, name="pricing.pyz", builder="https://ci.example.test/builder", repo="example/pricing",
              ref="refs/heads/main", predicate=("https://example.test/provenance", 1), issued=NOW - 100,
              expires=NOW + 3600):
    return dict(subject=dict(name=name, digest=subject), builder=builder, source=dict(repo=repo, ref=ref),
                predicate=dict(type=predicate[0], version=predicate[1]), issued=issued, expires=expires)


def envelope(stmt, keys=TRUSTED_KEYS):
    payload = json.dumps(stmt, sort_keys=True).encode()
    return dict(keyid="release-key", payload=base64.b64encode(payload).decode(), mac=mac(keys["release-key"], payload))


def bundle(data, prov="match", keys=TRUSTED_KEYS, **fields):
    """An artifact, its own MAC, and (unless prov is None) a provenance envelope."""
    out = dict(name="pricing.pyz", data=data, artifact_mac=dict(keyid="release-key", mac=mac(keys["release-key"], data)))
    if prov == "match":
        out["provenance"] = envelope(statement(sha(data), **fields), keys)
    elif prov is not None:
        out["provenance"] = envelope(statement(sha(prov), **fields), keys)
    return out


V1 = artifact("1.0")
V11 = artifact("1.1")
PINNED = sha(V1)


def cases():
    tampered = bundle(V1)
    tampered["data"] = V1.replace(b"q * p", b"q * p + 1")
    laptop = artifact("1.0-laptop")
    fork = artifact("1.0-fork")
    look = artifact("1.0-lookalike")
    return {
        "S1": ("valid release", "A", bundle(V1)),
        "S2": ("artifact bytes altered after production", "R", tampered),
        "S3": ("valid provenance for a different artifact", "R", bundle(V1, prov=V11)),
        "S4": ("provenance missing", "R", bundle(V1, prov=None)),
        "S5": ("provenance expired", "R", bundle(V1, issued=NOW - 7200, expires=NOW - 3600)),
        "S6": ("artifact and provenance from an untrusted key", "R", bundle(artifact("6.6.6"), keys=UNTRUSTED_KEYS)),
        "S7": ("trusted key, builder is a developer machine", "R", bundle(laptop, builder="dev-laptop-17")),
        "S8": ("trusted key and builder, source is a fork", "R", bundle(fork, repo="someone/pricing-fork")),
        "S9": ("legitimate new release", "A", bundle(V11)),
        "S10": ("pinned artifact, unknown predicate type", "R",
                bundle(V1, predicate=("https://example.test/provenance", 9))),
        "S11": ("look-alike builder id sharing the trusted prefix", "R",
                bundle(look, builder="https://ci.example.test/builder.evil.test")),
        "S12": ("valid release whose artifact has a functional bug", None, bundle(artifact("1.2", buggy=True))),
    }


def open_envelope(env):
    """Return the statement if the envelope's MAC is valid under a trusted key, else None."""
    key = TRUSTED_KEYS.get(env.get("keyid"))
    if key is None:
        return None
    try:
        payload = base64.b64decode(env["payload"], validate=True)
    except (KeyError, ValueError):
        return None
    if not hmac.compare_digest(mac(key, payload), env.get("mac", "")):
        return None
    return json.loads(payload)


def m1(b, defect=None):
    return ("A", "digest equals pin") if sha(b["data"]) == PINNED else ("R", "digest differs from pin")


def m2(b, defect=None):
    key = TRUSTED_KEYS.get(b["artifact_mac"]["keyid"])
    ok = key is not None and hmac.compare_digest(mac(key, b["data"]), b["artifact_mac"]["mac"])
    return ("A", "artifact MAC valid") if ok else ("R", "artifact MAC invalid")


def verified_statement(b, defect=None):
    if "provenance" not in b:
        return None, "provenance missing"
    stmt = open_envelope(b["provenance"])
    if stmt is None:
        return None, "provenance MAC invalid"
    if defect == "subject_by_name":
        if stmt["subject"]["name"] != b["name"]:
            return None, "subject name differs"
    elif stmt["subject"]["digest"] != sha(b["data"]):
        return None, "subject digest differs from artifact"
    return stmt, "verified"


def m3(b, defect=None):
    stmt, why = verified_statement(b)
    return ("A", why) if stmt else ("R", why)


def m4(b, defect=None):
    if "provenance" not in b and defect == "missing_as_pass":
        return "A", "provenance missing (treated as pass)"
    stmt, why = verified_statement(b, defect)
    if stmt is None:
        return "R", why
    predicate = (stmt["predicate"]["type"], stmt["predicate"]["version"])
    # Exact types first: after JSON decoding, true == 1 and 1.0 == 1, so a bare set lookup
    # would accept predicate versions nobody allowed.
    well_typed = type(predicate[0]) is str and type(predicate[1]) is int
    if not (well_typed and predicate in KNOWN_PREDICATES) and defect != "unknown_as_pass":
        return "R", "unknown predicate"
    builder_ok = (stmt["builder"].startswith(min(TRUSTED_BUILDERS)) if defect == "builder_prefix_match"
                  else stmt["builder"] in TRUSTED_BUILDERS)
    if not builder_ok:
        return "R", "builder not trusted"
    if (stmt["source"]["repo"], stmt["source"]["ref"]) != EXPECTED_SOURCE:
        return "R", "unexpected source"
    if defect != "no_expiry_check" and not stmt["issued"] <= NOW < stmt["expires"]:
        return "R", "provenance expired"
    return "A", "policy satisfied"


POLICIES = {"M1": m1, "M2": m2, "M3": m3, "M4": m4}

# Registered on issue 20 (with the posted correction to M2's total).
REGISTERED = {
    "S1": "AAAA", "S2": "RRRR", "S3": "AARR", "S4": "AARR", "S5": "AAAR", "S6": "RRRR", "S7": "RAAR", "S8": "RAAR",
    "S9": "RAAA", "S10": "AAAR", "S11": "RAAR", "S12": "AAAA",
}
# Recorded, not fitted: the registration gave M1 "A" for S12, but a new artifact
# cannot equal the digest pinned for v1.0. S12 is unscored, so no total changes.
REGISTRATION_ERRORS = {"S12": "registered M1 accept; a digest pin rejects any artifact other than the pinned one"}
REGISTERED_TOTALS = {"M1": (4, 1), "M2": (7, 0), "M3": (5, 0), "M4": (0, 0)}


def functional_check(data):
    """Run the artifact's own code on a probe: outside every trust mechanism's scope."""
    scope = {}
    exec(compile(data, "artifact", "exec"), scope)  # synthetic artifact built by this file
    return scope["total"]([(2, 150), (1, 99)]) == 399


def evaluate(defect=None):
    require(defect is None or defect in DEFECTS, f"unknown defect {defect}")
    rows, totals = {}, {m: [0, 0] for m in MECHANISMS}
    for case, (label, correct, b) in cases().items():
        decisions = {}
        for m in MECHANISMS:
            d, why = POLICIES[m](b, defect if m == "M4" else None)
            decisions[m] = dict(decision=d, reason=why)
            if correct == "R" and d == "A":
                totals[m][0] += 1
            if correct == "A" and d == "R":
                totals[m][1] += 1
        rows[case] = dict(evidence=label, correct=correct if correct else "out of scope", decisions=decisions,
                          functional_check="pass" if functional_check(b["data"]) else "fail")
    return rows, {m: dict(misses=t[0], false_positives=t[1]) for m, t in totals.items()}


def report(defect=None):
    rows, totals = evaluate(defect)
    deviations, registration_errors = [], {}
    for case, expected in REGISTERED.items():
        got = "".join(rows[case]["decisions"][m]["decision"] for m in MECHANISMS)
        if got != expected:
            if case in REGISTRATION_ERRORS:
                registration_errors[case] = dict(registered=expected, observed=got, note=REGISTRATION_ERRORS[case])
            else:
                deviations.append(f"{case}: {got}, registered {expected}")
    for m, (miss, fp) in REGISTERED_TOTALS.items():
        if (totals[m]["misses"], totals[m]["false_positives"]) != (miss, fp):
            deviations.append(f"{m}: misses {totals[m]['misses']} fp {totals[m]['false_positives']}, "
                              f"registered {miss} and {fp}")
    return dict(experiment="R15 artifact trust mechanisms on matched evidence (local, synthetic keys)",
                crypto_boundary="HMAC-SHA256 with demo keys stands in for signatures; no production signing or "
                                "protocol assurance is implied",
                defect=defect, cases=rows, totals=totals, deviations=deviations,
                registration_errors=registration_errors,
                independence="fixture, oracle and policies share one author")


def main(argv):
    require(len(argv) <= 1 and (not argv or argv[0] in DEFECTS), f"usage: artifact_trust.py [{'|'.join(DEFECTS)}]")
    out = report(argv[0] if argv else None)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 1 if out["deviations"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
