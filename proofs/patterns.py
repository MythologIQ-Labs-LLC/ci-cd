"""Constructed examples, not historical evidence or a production policy engine."""
from __future__ import annotations
import argparse
import hashlib
import json
from itertools import product


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def gate(states):
    return bool(states) and all(state == "success" for state in states)


def route(paths):
    # An empty, unknown or policy-affecting change is not evidence of safety.
    if not paths or any(not p.startswith(("docs/", "src/")) for p in paths):
        return "full"
    return "docs" if all(p.startswith("docs/") for p in paths) else "full"


def closure(changed, dependents, complete):
    if not complete:
        return None
    reached = set(changed)
    pending = list(changed)
    while pending:
        for nxt in dependents.get(pending.pop(), ()):
            if nxt not in reached:
                reached.add(nxt)
                pending.append(nxt)
    return reached


def retry(outcomes, budget):
    for attempt, outcome in enumerate(outcomes[:budget], 1):
        if outcome != "transient":
            return outcome, attempt
    return "exhausted", min(len(outcomes), budget)


def reusable(receipt, identity):
    return receipt == {"identity": digest(identity), "result": "success"}


def commit_effect(store, key, payload):
    fingerprint = digest(payload)
    if key in store:
        return "duplicate" if store[key] == fingerprint else "conflict"
    store[key] = fingerprint
    return "applied"


def admit(active, cap, used, limit, requested):
    return requested > 0 and active < cap and used + requested <= limit


def authority(epoch, receiving_epoch, allowed):
    return allowed and epoch == receiving_epoch


def recovery(prior, restored, readback):
    return restored == prior and readback == prior


def batch_cost(n, group, setup, per_item):
    if min(n, group) <= 0:
        raise ValueError("positive n and group required")
    return ((n + group - 1) // group) * setup + n * per_item


def transfer(incumbent, successor, outcomes):
    """Compare two admission policies outcome by outcome; any difference holds transfer."""
    differences = [o for o in outcomes if incumbent([o]) != successor([o])]
    return ("investigate_before_transfer" if differences else "eligible_for_review"), differences


def require(condition):
    """Keep fixture checks active even under Python optimized execution."""
    if not condition:
        raise AssertionError("constructed fixture condition failed")


def run(name):
    if name == "assurance":
        require(gate(["success", "success"]))
        for outcome in ("failure", "cancelled", "skipped", "missing"):
            require(not gate(["success", outcome]))
        require(not gate([]))
        return {"admit_complete": True, "deny_incomplete": True}
    if name == "routing":
        require(route(["docs/a.md"]) == "docs")
        for paths in ([], ["src/app.py"], [".github/workflows/ci.yml"], ["unknown"], ["docs/a.md", "src/app.py"]):
            require(route(paths) == "full")
        return {"docs_only": "docs", "unknown_or_source": "full"}
    if name == "invalidation":
        graph = {"source": ["build"], "build": ["test", "package"], "package": ["release"]}
        require(closure(["source"], graph, True) == set(["source", "build", "test", "package", "release"]))
        require(closure(["source"], graph, False) is None)
        require(closure(["a"], {"a": ["b"], "b": ["a"]}, True) == {"a", "b"})
        return {"known_closure": len(closure(["source"], graph, True)), "incomplete_graph": "hold"}
    if name == "batching":
        individual = batch_cost(8, 1, 10, 2)
        batched = batch_cost(8, 4, 10, 2)
        require((individual, batched) == (96, 36))
        require(batch_cost(9, 4, 10, 2) == 48)
        for invalid in ((0, 4), (8, 0)):
            try:
                batch_cost(*invalid, 10, 2)
            except ValueError:
                pass
            else:
                require(False)
        # This arithmetic excludes isolation, delay, and merge conflicts.
        return {"individual_work": individual, "batched_work": batched, "excluded_costs": ["delay", "isolation", "conflicts"]}
    if name == "retry":
        require(retry(["transient", "success"], 3) == ("success", 2))
        require(retry(["assertion", "success"], 3) == ("assertion", 1))
        require(retry(["transient"] * 5, 3) == ("exhausted", 3))
        # The budget bounds attempts even when a later attempt would succeed.
        require(retry(["transient", "transient", "transient", "success"], 3) == ("exhausted", 3))
        require(retry(["transient"], 3) == ("exhausted", 1))
        budget = 3
        return {"transient_recovery": True, "assertion_retried": False, "limit": budget}
    if name == "reuse":
        identity = {"source": "A", "dependencies": "D", "environment": "E", "oracle": "O", "policy": "P"}
        receipt = {"identity": digest(identity), "result": "success"}
        require(reusable(receipt, identity))
        for key in identity:
            require(not reusable(receipt, {**identity, key: "changed"}))
        require(not reusable({}, identity))
        require(not reusable({**receipt, "result": "failure"}, identity))
        return {"identical": "reuse", "changed_or_missing": "requalify"}
    if name == "artifact":
        original = {"name": "fixture", "version": 1}
        expected = digest(original)
        require(digest({"version": 1, "name": "fixture"}) == expected)
        require(digest({**original, "version": 2}) != expected)
        return {"same_content": True, "changed_content": "reject", "signer_authenticated": False}
    if name == "equivalence":
        # Canonical JSON is the selected contract, not universal host equivalence.
        require(digest({"a": 1, "b": 2}) == digest({"b": 2, "a": 1}))
        require(digest({"a": 1, "b": 3}) != digest({"a": 1, "b": 2}))
        return {"contract_equal": True, "different_output": "hold"}
    if name == "recovery":
        prior = {"version": 1, "schema": 1}
        require(recovery(prior, prior.copy(), prior.copy()))
        require(not recovery(prior, {"version": 1, "schema": 2}, prior.copy()))
        require(not recovery(prior, prior.copy(), None))
        return {"restored_with_readback": True, "partial_or_unobserved": "hold"}
    if name == "idempotency":
        store = {}
        require(commit_effect(store, "change-1", {"version": 1}) == "applied")
        require(commit_effect(store, "change-1", {"version": 1}) == "duplicate")
        require(commit_effect(store, "change-1", {"version": 2}) == "conflict")
        require(len(store) == 1)
        return {"same_request": "duplicate", "different_request": "conflict"}
    if name == "capacity":
        require(admit(1, 2, 5, 10, 5))
        require(admit(0, 2, 0, 10, 1))
        require(not admit(2, 2, 5, 10, 1))
        require(not admit(0, 2, 9, 10, 2))
        require(not admit(0, 2, 0, 10, 0))
        return {"eligible": "admit", "capacity_or_budget_exhausted": "defer"}
    if name == "authority":
        require(authority(2, 2, True))
        require(not authority(1, 2, True))
        require(not authority(2, 2, False))
        return {"current_grant": "admit", "stale_or_denied": "hold"}
    if name == "migration":
        candidates = ["success", "failure", "cancelled", "missing"]
        # A permissive successor cannot silently replace a stricter incumbent.
        cases = [(a, b) for a, b in product(candidates, repeat=2) if a != b]
        require(len(cases) == 12)
        require(all(a != b for a, b in cases))
        permissive = lambda states: bool(states) and all(s != "failure" for s in states)
        policy, differences = transfer(gate, permissive, candidates)
        require((policy, differences) == ("investigate_before_transfer", ["cancelled", "missing"]))
        require(transfer(gate, gate, candidates) == ("eligible_for_review", []))
        return {"different_outcomes": len(cases), "policy": "investigate_before_transfer"}
    raise ValueError(name)


NAMES = ("assurance", "routing", "invalidation", "batching", "retry", "reuse", "artifact", "equivalence", "recovery", "idempotency", "capacity", "authority", "migration")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pattern", nargs="?", default="all", choices=(*NAMES, "all"))
    args = parser.parse_args()
    selected = NAMES if args.pattern == "all" else (args.pattern,)
    print(json.dumps({name: run(name) for name in selected}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
