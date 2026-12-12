"""Constructed shadow comparison; never authorizes policy transfer."""
import argparse
import json
import os

CASES = {"complete": ["success", "success"], "failed": ["success", "failure"],
         "missing": ["success", "missing"], "cancelled": ["success", "cancelled"]}


def observe(arm):
    if arm not in {"incumbent", "candidate"}:
        raise ValueError("unknown arm")
    # Deliberately permissive successor for an adverse teaching example.
    return {case: (all(s == "success" for s in states) if arm == "incumbent"
                   else any(s == "success" for s in states))
            for case, states in CASES.items()}


def compare(incumbent, candidate):
    for report in (incumbent, candidate):
        if not isinstance(report, dict) or set(report) != set(CASES) or any(type(v) is not bool for v in report.values()):
            raise ValueError("incomplete or invalid observation roster")
    differences = sorted(case for case in CASES if incumbent[case] != candidate[case])
    return {"differences": differences, "transfer": "hold" if differences else "not_authorized"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("incumbent", "candidate", "compare"))
    args = parser.parse_args()
    if args.mode == "compare":
        report = compare(json.loads(os.environ["INCUMBENT"]), json.loads(os.environ["CANDIDATE"]))
    else:
        report = observe(args.mode)
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
