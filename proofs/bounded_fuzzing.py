"""Constructed bounded-fuzzing demonstration for Chapter 1.

A small parser reads bytes from outside. A fuzz target feeds it generated input
and reports anything other than an accepted record or a documented refusal. The
question here is whether the target itself can be trusted, so each target is run
against the current parser and against two copies with one planted fault each.
A target qualifies only if the current parser is clean, every planted fault is
found and the parser accepted at least one input.

    python proofs/bounded_fuzzing.py                  # qualify all four targets; print JSON
    python proofs/bounded_fuzzing.py qualify good     # one target; exit 1 if it is refused
    python proofs/bounded_fuzzing.py replay           # saved samples only; deterministic
    python proofs/bounded_fuzzing.py search --seconds 300 --save DIR   # new inputs, time-limited

The generator is a few lines of random mutation, not a coverage-guided engine.
It measures nothing about fault frequency or about any fuzzing tool. The search
has no per-input time or memory limit: an input that hangs the parser is stopped
only by the job's own timeout.
"""
import argparse
import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path

MAGIC = b"REL1"
RUNS = 2000


class Rejected(ValueError):
    """The documented refusal of an invalid record."""


class WrongAnswer(Exception):
    """The parser accepted input but its result does not describe that input."""


def make_parser(check_header=True, check_value=True):
    """Parser for: MAGIC, field count, then per field a key length, key, 2-byte value length and value.

    Turning a check off plants the matching fault."""
    def parse(data):
        if check_header and len(data) < 5:
            raise Rejected("short header")
        count = data[4]
        if data[:4] != MAGIC:
            raise Rejected("wrong magic")
        fields, at = {}, 5
        for _ in range(count):
            size = data[at] if at < len(data) else 0
            key = data[at + 1:at + 1 + size]
            at += 1 + size
            if not size or len(key) != size or not (key.isalpha() and key.islower()):
                raise Rejected("bad key")
            prefix = data[at:at + 2]
            if len(prefix) != 2:
                raise Rejected("short value length")
            size = int.from_bytes(prefix, "big")
            value = data[at + 2:at + 2 + size]
            at += 2 + size
            if check_value and len(value) != size:
                raise Rejected("short value")
            if key.decode() in fields:
                raise Rejected("repeated key")
            try:
                fields[key.decode()] = value.decode("utf-8")
            except UnicodeDecodeError:
                raise Rejected("value is not UTF-8") from None
        if at < len(data):
            raise Rejected("trailing bytes")
        return fields
    return parse


def encode(fields):
    out = MAGIC + bytes([len(fields)])
    for key, value in fields.items():
        raw = value.encode("utf-8")
        out += bytes([len(key)]) + key.encode() + len(raw).to_bytes(2, "big") + raw
    return out


parse = make_parser()
PLANTED = {
    "short-header": make_parser(check_header=False),  # reads past the end: an unexpected exception
    "short-value": make_parser(check_value=False),    # accepts a truncated value: a wrong answer, no exception
}


# A target returns True if the parser accepted the input and False if it refused it.
# Any other exception is a finding. The checks raise; `assert` would vanish under -O.
def good(parse, data):
    try:
        fields = parse(data)
    except Rejected:
        return False
    if encode(fields) != data:
        raise WrongAnswer("re-encoding the result does not give the input back")
    return True


def crash_only(parse, data):
    """Defective: no check on the answer."""
    try:
        parse(data)
    except Rejected:
        return False
    return True


def swallows_errors(parse, data):
    """Defective: treats every error, including its own finding, as a refusal."""
    try:
        return good(parse, data)
    except Exception:
        return False


def misframed(parse, data):
    """Defective: adds a byte the format does not have, so the parser refuses every input."""
    return good(parse, b"\x00" + data)


TARGETS = {"good": good, "crash-only": crash_only, "swallows-errors": swallows_errors, "misframed": misframed}

# (name, input, whether the parser must accept it). The last two are the inputs that the good target
# first found on each faulty copy; they stay here for good. Searches start from the valid samples only.
SAMPLES = [
    ("valid-empty", encode({}), True),
    ("valid-one-field", encode({"name": "demo"}), True),
    ("valid-two-fields", encode({"name": "demo", "note": "caf\u00e9"}), True),
    ("found-short-header", bytes.fromhex("52454c07"), False),
    ("found-short-value", bytes.fromhex("52454c3101046e616d6552454c3100"), False),
]
VALID = [data for _, data, accepted in SAMPLES if accepted]


def mutate(rng, pool):
    """One to four random edits of a valid sample. Uses only rng.random(), whose sequence is stable."""
    def below(n):
        return int(rng.random() * n)
    data = bytearray(pool[below(len(pool))])
    for _ in range(1 + below(4)):
        at, op = below(len(data) + 1), below(5)
        if op == 0:
            data[at:at + 1] = bytes([below(256)])
        elif op == 1:
            data[at:at] = bytes([below(256)])
        elif op == 2:
            del data[at:at + 1 + below(4)]
        elif op == 3:
            del data[at:]
        else:
            other = pool[below(len(pool))]
            data[at:] = other[below(len(other) + 1):]
    return bytes(data)


def search(target, parser, runs=None, seconds=None, seed=1):
    """Run valid samples, then mutations of them, until a finding, `runs` inputs or `seconds`."""
    rng, done, accepted, new, finding = random.Random(seed), 0, 0, set(), None
    start = time.monotonic()
    end = None if seconds is None else start + seconds
    while (runs is None or done < runs) and (end is None or time.monotonic() < end):
        data = VALID[done] if done < len(VALID) else mutate(rng, VALID)
        done += 1
        try:
            if target(parser, data):
                accepted += 1
                if data not in VALID:
                    new.add(hashlib.sha256(data).digest())
        except (Exception, SystemExit) as error:  # a parser that exits must not end the search as a success
            finding = dict(kind=type(error).__name__, input=data)
            break
    return dict(executed=done, accepted=accepted, accepted_new=len(new), seconds=time.monotonic() - start, finding=finding)


def qualify(target, planted=None, current=parse, runs=RUNS):
    clean = search(target, current, runs)
    reasons, faults = [], {}
    if clean["finding"]:
        reasons.append("finding on the current parser")
    if not clean["accepted"]:
        reasons.append("no input was accepted")
    for name, parser in (PLANTED if planted is None else planted).items():
        result = search(target, parser, runs)
        hit = result["finding"]
        # Never print the input: a faulty copy shares the current parser's code, so it can expose a real fault too.
        faults[name] = dict(found=bool(hit), executed=result["executed"], kind=hit and hit["kind"])
        if not hit:
            reasons.append(f"planted fault not found: {name}")
    return dict(qualified=not reasons, reasons=reasons, executed=clean["executed"], accepted=clean["accepted"],
                accepted_new=clean["accepted_new"], planted_faults=faults)


def replay(target=good, parser=parse):
    """Run every saved sample once. Returns the problems found."""
    problems = []
    for name, data, expected in SAMPLES:
        try:
            accepted = target(parser, data)
        except (Exception, SystemExit) as error:
            problems.append(f"{name}: {type(error).__name__}")
            continue
        if accepted != expected:
            problems.append(f"{name}: {'accepted' if accepted else 'refused'}")
    return problems


def report_search(result, directory):
    """Log lines for a search. A finding's bytes go to `directory`, never to the log."""
    lines = [f"ran {result['seconds']:.0f} s, executed {result['executed']}, accepted {result['accepted']}, "
             f"of which {result['accepted_new']} distinct new inputs"]
    hit = result["finding"]
    if hit:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / hashlib.sha256(hit["input"]).hexdigest()[:16]).write_bytes(hit["input"])
        # No digest either: a short input can be recovered from one by trying every value.
        lines.append(f"finding: {hit['kind']}, {len(hit['input'])} bytes, saved in {directory}")
    elif not result["accepted"]:
        lines.append("refused: no input was accepted, so the search says nothing about accepted input")
    return lines


def search_exit(result):
    return 1 if result["finding"] or not result["accepted"] else 0


def time_limit(text):
    seconds = float(text)
    if not (math.isfinite(seconds) and seconds > 0):
        raise argparse.ArgumentTypeError("must be a positive, finite number of seconds")
    return seconds


def run():
    return dict(
        experiment="Bounded fuzzing: which targets can be trusted (constructed; one parser, two planted faults)",
        inputs_per_search=RUNS,
        targets={name: qualify(target) for name, target in TARGETS.items()},
        replay=dict(samples=len(SAMPLES), current_parser=replay(),
                    planted={name: replay(parser=parser) for name, parser in PLANTED.items()}),
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("qualify").add_argument("target", choices=sorted(TARGETS))
    commands.add_parser("replay")
    long_run = commands.add_parser("search")
    long_run.add_argument("--seconds", type=time_limit, required=True)
    long_run.add_argument("--save", type=Path, required=True, help="private directory for inputs that expose a fault")
    args = parser.parse_args(argv)
    if args.command == "qualify":
        row = qualify(TARGETS[args.target])
        print(json.dumps(row, indent=2))
        return 0 if row["qualified"] else 1
    if args.command == "replay":
        problems = replay(good, parse)
        print("\n".join(problems) or f"{len(SAMPLES)} saved samples behave as recorded")
        return 1 if problems else 0
    if args.command == "search":
        result = search(good, parse, seconds=args.seconds, seed=None)
        print("\n".join(report_search(result, args.save)))
        return search_exit(result)
    report = run()
    print(json.dumps(report, indent=2))
    # The demonstration holds only if the good target qualifies and every defective one is refused.
    return 0 if all(row["qualified"] == (name == "good") for name, row in report["targets"].items()) else 1


if __name__ == "__main__":
    sys.exit(main())
