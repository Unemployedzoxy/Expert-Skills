#!/usr/bin/env python3
"""Choose an economical JEA review path; not an acceptance decision."""
import argparse
import json


def route(gates, semantic=False, required=False, high_risk=False,
          independent=False, comparison=False, disagreement=False):
    if gates == "failed":
        return "revise"
    if gates != "passed":
        return "needs-evidence"
    if high_risk or independent or comparison or disagreement:
        return "full"
    if required or semantic:
        return "compact"
    return "objective-only"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gates", choices=("passed", "failed", "pending", "unknown"), required=True,
                        help="Status of applicable pre-JEA objective checks, excluding the JEA gate itself; never assume passed")
    for flag in ("semantic", "required", "high-risk", "independent", "comparison", "disagreement"):
        parser.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    result = route(**vars(args))
    print(json.dumps({"route": result, "acceptance": "not-evaluated"}, separators=(",", ":")))


if __name__ == "__main__":
    main()
