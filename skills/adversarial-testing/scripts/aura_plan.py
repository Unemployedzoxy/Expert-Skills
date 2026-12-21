#!/usr/bin/env python3
"""Rank explicitly declared AURA probes; never runs or certifies tests."""
import argparse
import json
from pathlib import Path

STATES = {"planned", "survived", "counterexample", "lead", "invalid-harness", "blocked"}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def integer(value, minimum, maximum=None):
    return type(value) is int and value >= minimum and (maximum is None or value <= maximum)


def plan(campaign):
    if not isinstance(campaign, dict):
        raise ValueError("campaign must be an object")
    for key in ("candidate_identity", "contract_id"):
        if not nonempty(campaign.get(key)):
            raise ValueError("missing " + key)
    budget = campaign.get("budget")
    probes = campaign.get("probes")
    if not integer(budget, 0) or not isinstance(probes, list) or not probes:
        raise ValueError("budget must be nonnegative integer and probes nonempty")
    seen = set()
    for probe in probes:
        if not isinstance(probe, dict) or not all(nonempty(probe.get(k)) for k in ("id", "invariant", "method")):
            raise ValueError("invalid probe identity, invariant or method")
        if probe["id"] in seen:
            raise ValueError("duplicate probe id")
        seen.add(probe["id"])
        if type(probe.get("required")) is not bool or not all(integer(probe.get(k), 1, 5) for k in ("impact", "weakness", "exposure")) or not integer(probe.get("cost"), 1):
            raise ValueError("invalid probe rank, cost or required flag")
        if not isinstance(probe.get("status"), str) or probe["status"] not in STATES:
            raise ValueError("invalid status")
        if probe["status"] in ("survived", "counterexample") and not nonempty(probe.get("evidence_id")):
            raise ValueError("observed result needs evidence_id")
        if probe["status"] in ("lead", "invalid-harness", "blocked") and not nonempty(probe.get("reason")):
            raise ValueError("unresolved result needs reason")

    def priority(p):
        return (not p["required"], -p["impact"], -p["weakness"], -p["exposure"], p["cost"], p["id"])

    pending = sorted((p for p in probes if p["status"] == "planned"), key=priority)
    defects = sorted(p["id"] for p in probes if p["status"] == "counterexample")
    unresolved = sorted(p["id"] for p in probes if p["required"] and p["status"] != "survived")
    unresolved_all = sorted(p["id"] for p in probes if p["status"] != "survived")
    selected, deferred = [], []
    remaining = budget
    mandatory_blocked = any(p["required"] and p["status"] in ("lead", "invalid-harness", "blocked") for p in probes)
    for p in pending:
        if defects or (not p["required"] and mandatory_blocked) or p["cost"] > remaining:
            deferred.append(p["id"])
            if p["required"]:
                mandatory_blocked = True
            continue
        selected.append(p["id"])
        remaining -= p["cost"]
    if defects:
        route = "revise"
    elif mandatory_blocked:
        route = "needs-evidence-or-budget"
    elif selected:
        route = "run-selected"
    elif unresolved:
        route = "needs-evidence-or-budget"
    else:
        route = "review-record"
    return {"candidate_identity": campaign["candidate_identity"], "contract_id": campaign["contract_id"],
            "selected": selected, "selected_cost": budget - remaining, "deferred": deferred,
            "unresolved_mandatory": unresolved, "unresolved_probes": unresolved_all, "counterexamples": defects,
            "route": route, "acceptance": "not-evaluated"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("campaign", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.campaign.read_text(encoding="utf-8"))
        result = plan(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
