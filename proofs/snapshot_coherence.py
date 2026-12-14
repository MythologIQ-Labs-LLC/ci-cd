"""Constructed multi-file snapshot coherence experiment (R06, issue #11).

Not a production cache, filesystem or provider model. Two related files and a
manifest are written by a deterministic, non-atomic writer; capture mechanisms
read them while writes are injected at named phases. There are no threads,
timers or real concurrency. The scenario table was pre-registered on issue #11
before this file existed; the registered expectations live in
test_snapshot_coherence.py and are compared, not edited, by the tests.

The single-file experiment in input_binding.py is separate and unchanged.
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

PAYLOAD = {"left.txt": {1: "alpha", 2: "beta"}, "right.txt": {1: "one", 2: "two"}}
FILES = ("left.txt", "right.txt")
# Independent oracle: literal expected outputs, not computed by transform().
ORACLE = {1: "ALPHA:ONE", 2: "BETA:TWO"}
HOOKS = ("before_P0", "after_P0", "after_R1", "after_R2", "after_P3")
MECHANISMS = ("M1-sequential", "M2-pre-post", "M3-manifest", "M4-conservative")


class Hold(Exception):
    """Raised when a mechanism refuses to admit the captured input."""


def content(name, generation, payload=None):
    return f"g={generation};{payload or PAYLOAD[name][generation]}".encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def label(data):
    """The generation number of a file: ``g=<ASCII digits>;`` then the payload.

    Malformed or incomplete generation fails closed: anything else is a hold."""
    try:
        head, sep, _ = data.decode("utf-8").partition(";")
    except UnicodeDecodeError:
        raise Hold("unparseable") from None
    digits = head[2:]
    if not sep or not head.startswith("g=") or not (digits.isascii() and digits.isdigit()):
        raise Hold("unparseable")
    return int(digits)


def payload(data):
    return data.decode().partition(";")[2]


def transform(left, right):
    return f"{payload(left).upper()}:{payload(right).upper()}"


class Store:
    """Fixture directory plus a write journal; every write is counted."""

    def __init__(self, root):
        self.root = Path(root)
        self.journal = []
        self.window_open = False

    def put(self, name, data):
        (self.root / name).write_bytes(data)
        self.journal.append((name, self.window_open))

    def remove(self, name):
        (self.root / name).unlink(missing_ok=True)
        self.journal.append((name, self.window_open))

    def get(self, name):
        path = self.root / name
        return path.read_bytes() if path.exists() else None

    def write_generation(self, generation, parts=("left.txt", "right.txt", "manifest.json")):
        """Non-atomic writer: left, then right, then the manifest."""
        for name in parts:
            if name == "manifest.json":
                self.put(name, manifest(generation))
            else:
                self.put(name, content(name, generation))

    def window_writes(self):
        return sum(1 for _, inside in self.journal if inside)


def manifest(generation, files=None):
    files = files or {name: content(name, generation) for name in FILES}
    return json.dumps({"generation": generation,
                       "sha256": {name: digest(data) for name, data in files.items()}},
                      sort_keys=True).encode()


# Schedules: hook name -> list of writer actions. Every schedule starts from a
# coherent generation-1 state written before capture begins.
def full(generation):
    return lambda s: s.write_generation(generation)


def only(name, generation):
    return lambda s: s.put(name, content(name, generation))


def rewrite_identical(s):
    for name in FILES:
        s.put(name, content(name, 1))


SCHEDULES = {
    "S1-stable": {},
    "S2-update-between-reads": {"after_R1": [full(2)]},
    "S3-writer-stopped-midway": {"before_P0": [lambda s: s.write_generation(2, parts=("left.txt",))]},
    "S4-aba-right": {"after_R1": [only("right.txt", 2)], "after_R2": [only("right.txt", 1)]},
    "S5-right-missing": {"before_P0": [lambda s: s.remove("right.txt")]},
    "S6-update-after-decision": {"after_P3": [full(2)]},
    "S7-identical-rewrite": {"after_R1": [rewrite_identical]},
    "S8-update-before-capture": {"before_P0": [full(2)]},
    "S9-incorrect-manifest": {"before_P0": [lambda s: s.put("manifest.json", manifest(2))]},
}

# Exploratory, added after the registered run; reported separately.
EXPLORATORY = {
    "X1-relabelled-tamper": {"after_R1": [lambda s: s.put("right.txt", content("right.txt", 1, "ONE-TAMPERED"))],
                             "after_R2": [only("right.txt", 1)]},
}


def mechanism_m1(store, hook):
    hook("before_P0")
    store.window_open = True
    hook("after_P0")
    left = store.get("left.txt")
    hook("after_R1")
    right = store.get("right.txt")
    hook("after_R2")
    store.window_open = False
    if left is None or right is None:
        raise Hold("missing")
    subject = (label(left), label(left))
    hook("after_P3")
    return left, right, subject


def mechanism_m2(store, hook):
    hook("before_P0")
    store.window_open = True
    before = {name: store.get(name) for name in FILES}
    hook("after_P0")
    left = store.get("left.txt")
    hook("after_R1")
    right = store.get("right.txt")
    hook("after_R2")
    after = {name: store.get(name) for name in FILES}
    store.window_open = False
    if None in before.values() or None in after.values() or left is None or right is None:
        raise Hold("missing")
    if {n: digest(d) for n, d in before.items()} != {n: digest(d) for n, d in after.items()}:
        raise Hold("changed during capture")
    subject = (label(before["left.txt"]), label(before["right.txt"]))
    hook("after_P3")
    return left, right, subject


def mechanism_m3(store, hook, check_digests=True):
    hook("before_P0")
    store.window_open = True
    raw = store.get("manifest.json")
    hook("after_P0")
    left = store.get("left.txt")
    hook("after_R1")
    right = store.get("right.txt")
    hook("after_R2")
    store.window_open = False
    if raw is None or left is None or right is None:
        raise Hold("missing")
    bound = json.loads(raw)
    generation = bound["generation"]
    for name, data in (("left.txt", left), ("right.txt", right)):
        if label(data) != generation:
            raise Hold("generation label differs from manifest")
        if check_digests and digest(data) != bound["sha256"][name]:
            raise Hold("digest differs from manifest")
    hook("after_P3")
    return left, right, (generation, generation)


def mechanism_m4(store, hook):
    hook("before_P0")
    store.window_open = True
    hook("after_P0")
    left = store.get("left.txt")
    hook("after_R1")
    right = store.get("right.txt")
    hook("after_R2")
    store.window_open = False
    if left is None or right is None:
        raise Hold("missing")
    if store.window_writes():
        raise Hold("write journal records a write during capture")
    if label(left) != label(right):
        raise Hold("captured labels disagree")
    hook("after_P3")
    return left, right, (label(left), label(left))


RUNNERS = {"M1-sequential": mechanism_m1, "M2-pre-post": mechanism_m2,
           "M3-manifest": mechanism_m3, "M4-conservative": mechanism_m4}


def live_generations(store):
    try:
        return tuple(label(store.get(name)) for name in FILES)
    except (AttributeError, Hold):
        return None


def stable_coherent(schedule):
    """Ground truth for 'valid coherent input': run the schedule with no reader
    and check that file bytes never changed within the window and that the
    files at decision time form one generation whose oracle output exists."""
    with tempfile.TemporaryDirectory() as tmp:
        store = Store(tmp)
        store.write_generation(1)
        snapshots = []
        for name in HOOKS[:-1]:
            for action in schedule.get(name, []):
                action(store)
            snapshots.append(tuple(store.get(f) for f in FILES))
        stable = len(set(snapshots)) == 1
        left, right = snapshots[-1]
        if left is None or right is None:
            return False
        try:
            gens = {label(left), label(right)}
        except Hold:
            return False
        return stable and len(gens) == 1 and transform(left, right) == ORACLE.get(gens.pop())


def trial(mechanism, schedule, runner=None, oracle=None):
    oracle = ORACLE if oracle is None else oracle
    runner = runner or RUNNERS[mechanism]
    with tempfile.TemporaryDirectory() as tmp:
        store = Store(tmp)
        store.write_generation(1)
        store.journal.clear()

        def hook(name):
            for action in schedule.get(name, []):
                action(store)

        try:
            left, right, subject = runner(store, hook)
            # What was consumed must itself be labelled; a malformed label is a hold.
            consumed = (label(left), label(right))
        except Hold as hold:
            return dict(decision="hold", reason=str(hold), coherent_input_held=stable_coherent(schedule))
        output = transform(left, right)
        live = live_generations(store)
        return dict(
            decision="accept",
            consumed=list(consumed),
            subject=list(subject),
            output=output,
            mixed=consumed[0] != consumed[1],
            oracle_ok=output in oracle.values() and oracle.get(consumed[0]) == output,
            misattributed=subject != consumed,
            stale=live != consumed,
        )


def summarize(results):
    summary = {}
    for mechanism in MECHANISMS:
        rows = [results[s][mechanism] for s in results]
        accepted = [r for r in rows if r["decision"] == "accept"]
        summary[mechanism] = dict(
            accepted=len(accepted),
            mixed=sum(r["mixed"] for r in accepted),
            misattributed=sum(r["misattributed"] for r in accepted),
            stale=sum(r["stale"] for r in accepted),
            oracle_failures=sum(not r["oracle_ok"] for r in accepted),
            holds=len(rows) - len(accepted),
            coherent_input_held=sum(r.get("coherent_input_held", False) for r in rows),
        )
    return summary


def run(schedules):
    results = {name: {m: trial(m, sched) for m in MECHANISMS} for name, sched in schedules.items()}
    return dict(results=results, summary=summarize(results))


def main(argv):
    report = dict(
        experiment="R06 multi-file snapshot coherence (constructed; no real concurrency)",
        registered=run(SCHEDULES),
        exploratory=run(EXPLORATORY) if "--exploratory" in argv else "not requested",
    )
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
