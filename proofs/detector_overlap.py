"""Constructed detector-overlap experiment for Chapter 1 (R04, issue #9).

One obligation (Euclidean division on a finite domain), six producer variants,
five detectors and six portfolios. The fixture, producers, detectors and truth
were written by one author; it measures nothing about fault frequency,
production detection rates or timing. Predictions were pre-registered on
issue #9 and are compared, not edited, by test_detector_overlap.py.
"""
import json
import sys

DOMAIN = [(n, d) for d in range(1, 6) for n in range(30)]
PASS, FAIL, ERROR = "pass", "fail", "error"


def truth(n, d):
    """Brute-force search over the specification; independent of divmod."""
    for q in range(n + 1):
        r = n - d * q
        if 0 <= r < d:
            return q, r
    raise ValueError("specification has no solution")


def _floor(n, d):
    return n // d, n % d


def f0_correct(n, d):
    return _floor(n, d)


def f1_upper_bound(n, d):
    q, r = _floor(n, d)
    return (q - 1, d) if r == 0 else (q, r)


def f2_lower_bound(n, d):
    q, r = _floor(n, d)
    return (q + 1, r - d) if r > 0 else (q, r)


def f3_equality(n, d):
    q, r = _floor(n, d)
    return q + 1, r


def f4_swapped(n, d):
    q, r = _floor(n, d)
    return r, q


def f5_missing(n, d):
    return None if n >= 27 else _floor(n, d)


PRODUCERS = {"F0-correct": f0_correct, "F1-upper-bound": f1_upper_bound, "F2-lower-bound": f2_lower_bound,
             "F3-equality": f3_equality, "F4-swapped": f4_swapped, "F5-missing": f5_missing}


def detector(check):
    def run(n, d, result):
        if result is None:
            return ERROR
        q, r = result
        return PASS if check(n, d, q, r) else FAIL
    return run


def _ref_bad(n, d):
    q = (n + d - 1) // d  # planted oracle error: quotient rounded up
    return q, n - d * q


DETECTORS = {
    "eq": detector(lambda n, d, q, r: n == d * q + r),
    "eq2": detector(lambda n, d, q, r: n - d * q == r),
    "bounds": detector(lambda n, d, q, r: 0 <= r < d),
    "ref": detector(lambda n, d, q, r: (q, r) == truth(n, d)),
    "ref_bad": detector(lambda n, d, q, r: (q, r) == _ref_bad(n, d)),
}

PORTFOLIOS = {
    "K1-full": ("ref", "eq", "bounds"),
    "K2-duplicate": ("eq", "eq2"),
    "K3-simplified": ("eq", "bounds"),
    "K4-reference": ("ref",),
    "K5-oracle-error": ("ref_bad", "eq"),
}
# Configured detectors whose outcome never arrives (for example skipped by routing).
SKIPPED = {"K3-bounds-skipped": (("eq", "bounds"), ("bounds",))}


def gate(outcomes, configured):
    """Admit only if every configured detector reported pass; absent means unknown."""
    if any(name not in outcomes for name in configured):
        return "hold-unknown"
    return "admit" if all(outcomes[name] == PASS for name in configured) else "hold"


def evaluate(configured, skipped=(), gate_fn=gate, detectors=None):
    detectors = detectors or DETECTORS
    rows = []
    for variant, produce in PRODUCERS.items():
        for n, d in DOMAIN:
            result = produce(n, d)
            faulty = result != truth(n, d)
            outcomes = {name: detectors[name](n, d, result) for name in configured if name not in skipped}
            rows.append(dict(variant=variant, n=n, d=d, faulty=faulty, outcomes=outcomes,
                             decision=gate_fn(outcomes, configured)))
    return rows


def summarize(rows, configured):
    faulty = [r for r in rows if r["faulty"]]
    legit = [r for r in rows if not r["faulty"]]
    missed = [r for r in faulty if r["decision"] == "admit"]
    return dict(
        detectors=list(configured),
        combinations=len(rows),
        faulty=len(faulty),
        legitimate=len(legit),
        missed=len(missed),
        missed_by_variant={v: sum(r["variant"] == v for r in missed) for v in PRODUCERS if any(r["variant"] == v for r in missed)},
        refused_legitimate=sum(r["decision"] != "admit" for r in legit),
        held_unknown=sum(r["decision"] == "hold-unknown" for r in rows),
        held_by_error_only=sum(r["faulty"] and r["decision"] == "hold" and FAIL not in r["outcomes"].values() for r in rows),
        detector_evaluations=sum(len(r["outcomes"]) for r in rows),
    )


def overlap(rows):
    """Per-variant counts of which detectors fail a faulty combination."""
    table = {}
    for r in rows:
        if r["faulty"]:
            key = "+".join(sorted(k for k, v in r["outcomes"].items() if v != PASS)) or "none"
            table.setdefault(r["variant"], {}).setdefault(key, 0)
            table[r["variant"]][key] += 1
    return table


def removals(base):
    out = {}
    for drop in [(x,) for x in base] + [(a, b) for i, a in enumerate(base) for b in base[i + 1:]]:
        kept = tuple(x for x in base if x not in drop)
        out["-".join(drop)] = summarize(evaluate(kept), kept)["missed"]
    return out


def run():
    portfolios = {name: summarize(evaluate(cfg), cfg) for name, cfg in PORTFOLIOS.items()}
    for name, (cfg, skipped) in SKIPPED.items():
        portfolios[name] = summarize(evaluate(cfg, skipped), cfg)
    full = PORTFOLIOS["K1-full"]
    return dict(
        experiment="R04 detector overlap (constructed; one obligation, finite domain)",
        portfolios=portfolios,
        overlap_full=overlap(evaluate(full)),
        removal_from_full=removals(full),
        # Every faulty combination and every refused legitimate one; any combination
        # not listed is legitimate and admitted.
        dispositions={name: [f'{r["variant"]} n={r["n"]} d={r["d"]} {"faulty" if r["faulty"] else "legitimate"} {r["decision"]}'
                             for r in evaluate(cfg) if r["faulty"] or r["decision"] != "admit"]
                      for name, cfg in PORTFOLIOS.items()},
    )


def main():
    print(json.dumps(run(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
