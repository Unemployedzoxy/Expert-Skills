#!/usr/bin/env python3
"""JEA deterministic decision routing; validates records, not truth of evidence."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


class InvalidRecord(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise InvalidRecord(message)


def exact(obj, fields, context):
    require(isinstance(obj, dict) and set(obj) == set(fields.split()),
            context + ": unexpected or missing fields")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def string(value, context):
    require(nonempty(value), context + ": expected nonempty string")


def integer(value, lo, hi, context):
    require(type(value) is int and lo <= value <= hi, context + ": invalid integer")


def unique(values, context):
    require(len(values) == len(set(values)), context + ": duplicate identifiers")


def rubric_digest(rubric):
    # Canonical UTF-8 JSON with recursively sorted keys and no extra whitespace.
    return "sha256:" + hashlib.sha256(json.dumps(
        rubric, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
        allow_nan=False).encode("utf-8")).hexdigest()


def read_json(path):
    def pairs(items):
        result = {}
        for key, val in items:
            require(key not in result, "duplicate JSON key: " + key)
            result[key] = val
        return result
    def invalid_constant(token):
        raise InvalidRecord("invalid JSON numeric constant: " + token)
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=pairs, parse_constant=invalid_constant)


def validate_rubric(r):
    exact(r, "rubric_id version min_reviews require_independent quality_threshold criteria", "rubric")
    string(r["rubric_id"], "rubric identifier")
    integer(r["version"], 1, 1000000, "rubric version")
    integer(r["min_reviews"], 1, 10, "minimum reviews")
    require(type(r["require_independent"]) is bool, "independence policy must be boolean")
    integer(r["quality_threshold"], 0, 100, "quality threshold")
    require(isinstance(r["criteria"], list) and 1 <= len(r["criteria"]) <= 100,
            "rubric must have 1–100 criteria")
    for c in r["criteria"]:
        exact(c, "id question kind weight min_score anchors", "criterion")
        string(c["id"], "criterion id")
        string(c["question"], "criterion question")
        require(c["kind"] in ("hard", "quality"), "invalid criterion kind")
        integer(c["weight"], 1, 100, "criterion weight")
        integer(c["min_score"], 1 if c["kind"] == "hard" else 0, 4, "minimum score")
        require(c["kind"] == "hard" or c["min_score"] == 0, "quality row minimum must be zero")
        require(isinstance(c["anchors"], list) and len(c["anchors"]) == 5 and
                all(nonempty(a) for a in c["anchors"]), "five nonempty anchors required")
    unique([c["id"] for c in r["criteria"]], "criteria")
    require(any(c["kind"] == "hard" for c in r["criteria"]), "at least one hard gate required")


def evidence_map(evidence, candidates):
    require(isinstance(evidence, list), "evidence must be a list")
    found = {}
    for e in evidence:
        exact(e, "id candidate locator observation status", "evidence")
        for key in ("id", "candidate", "locator", "observation"):
            string(e[key], "evidence " + key)
        require(e["candidate"] in candidates, "stale or unknown evidence candidate")
        require(e["status"] in ("observed", "reported", "unavailable"), "invalid evidence status")
        require(e["id"] not in found, "duplicate evidence id: " + e["id"])
        found[e["id"]] = e
    return found


def check_refs(refs, evidence, candidates, numeric):
    require(isinstance(refs, list) and all(nonempty(i) for i in refs), "invalid evidence references")
    unique(refs, "rating evidence")
    require(all(i in evidence for i in refs), "unknown evidence reference")
    if numeric:
        seen = {evidence[i]["candidate"] for i in refs if evidence[i]["status"] == "observed"}
        require(candidates <= seen, "numeric judgment needs observed evidence for each candidate")


def evaluate(rubric, record, candidate, contract):
    validate_rubric(rubric)
    string(candidate, "expected candidate")
    string(contract, "expected contract")
    exact(record, "candidate contract rubric_digest evidence reviews", "review record")
    require(record["candidate"] == candidate, "candidate mismatch")
    require(record["contract"] == contract, "contract mismatch")
    require(record["rubric_digest"] == rubric_digest(rubric), "rubric identity mismatch")
    evidence = evidence_map(record["evidence"], {candidate})
    criteria = {c["id"]: c for c in rubric["criteria"]}
    reviews = record["reviews"]
    require(isinstance(reviews, list) and 1 <= len(reviews) <= 10, "1–10 reviews required")
    sessions, reviewers = [], []
    all_ratings = {i: [] for i in criteria}
    independent = 0
    for rev in reviews:
        exact(rev, "reviewer session method ratings", "review")
        string(rev["reviewer"], "reviewer")
        string(rev["session"], "session")
        require(rev["method"] in ("sequential", "independent"), "unknown review method")
        sessions.append(rev["session"])
        reviewers.append(rev["reviewer"])
        if rev["method"] == "independent":
            independent += 1
        ratings = rev["ratings"]
        require(isinstance(ratings, list), "ratings must be a list")
        ids = []
        for rating in ratings:
            exact(rating, "id score reason evidence_ids", "rating")
            string(rating["id"], "rating id")
            require(rating["id"] in criteria, "unknown criterion")
            ids.append(rating["id"])
            string(rating["reason"], "rating reason")
            score = rating["score"]
            if score is not None:
                integer(score, 0, 4, "rating")
            check_refs(rating["evidence_ids"], evidence, {candidate}, score is not None)
            all_ratings[rating["id"]].append(score)
        unique(ids, "ratings")
        require(set(ids) == set(criteria), "review must cover every criterion exactly once")
    unique(sessions, "review sessions")
    unique(reviewers, "reviewer identifiers")
    review_gaps = []
    if len(reviews) < rubric["min_reviews"]:
        review_gaps.append("minimum review count not met")
    if rubric["require_independent"] and independent < max(2, rubric["min_reviews"]):
        review_gaps.append("required declared independent reviews not present")
    summary, unres, hard_fail = [], [], []
    weighted, total = 0, 0
    for cid, c in criteria.items():
        vals = all_ratings[cid]
        numbers = [v for v in vals if v is not None]
        reasons = []
        if len(numbers) != len(vals):
            reasons.append("abstention")
        if numbers and max(numbers) - min(numbers) >= 2:
            reasons.append("score disagreement")
        if c["kind"] == "hard" and numbers and min(numbers) < c["min_score"] <= max(numbers):
            reasons.append("hard-gate disagreement")
        if reasons or not numbers:
            unres.append(cid)
            summary.append({"id": cid, "scores": vals, "score": None, "status": "unresolved",
                            "reasons": reasons})
            continue
        score = min(numbers)
        weighted += c["weight"] * score
        total += c["weight"] * 4
        status = "scored"
        if c["kind"] == "hard":
            status = "pass" if score >= c["min_score"] else "fail"
            if status == "fail":
                hard_fail.append(cid)
        summary.append({"id": cid, "scores": vals, "score": score, "status": status, "reasons": []})
    aggregate = None if unres or review_gaps else round(100 * weighted / total, 2)
    if hard_fail:
        route = "revise"
    elif unres or review_gaps:
        route = "needs-review"
    elif 100 * weighted < rubric["quality_threshold"] * total:
        route = "revise"
    else:
        route = "eligible-for-review"
    return {"candidate": candidate, "contract": contract, "rubric_digest": rubric_digest(rubric),
            "route": route, "aggregate": aggregate, "criteria": summary,
            "unresolved": unres, "hard_failures": hard_fail, "review_gaps": review_gaps,
            "declared_independent_reviews": independent,
            "limitations": "Record consistency only; inspect actual evidence and reviewer provenance. Not release authorization."}


def pairwise(record, candidate_a, candidate_b, expected_rubric):
    for val in (candidate_a, candidate_b, expected_rubric):
        string(val, "expected pairwise identity")
    require(candidate_a != candidate_b and not ({candidate_a, candidate_b} & {"tie", "abstain", "unresolved"}), "pairwise candidates must be distinct non-reserved identities")
    exact(record, "candidate_a candidate_b rubric_digest evidence passes", "pairwise record")
    require((record["candidate_a"], record["candidate_b"], record["rubric_digest"]) ==
            (candidate_a, candidate_b, expected_rubric), "pairwise identity mismatch")
    candidates = {candidate_a, candidate_b}
    evidence = evidence_map(record["evidence"], candidates)
    passes = record["passes"]
    require(isinstance(passes, list) and len(passes) == 2, "exactly two ordered passes required")
    outcomes, orders, sessions, judges = [], [], [], []
    for item in passes:
        exact(item, "order choice reason evidence_ids judge session", "pairwise pass")
        require(item["order"] in ([candidate_a, candidate_b], [candidate_b, candidate_a]),
                "invalid candidate ordering")
        require(item["choice"] in ("left", "right", "tie", "abstain"), "invalid choice")
        for key in ("reason", "judge", "session"):
            string(item[key], key)
        check_refs(item["evidence_ids"], evidence, candidates, item["choice"] != "abstain")
        orders.append(tuple(item["order"]))
        sessions.append(item["session"])
        judges.append(item["judge"])
        choice = item["choice"]
        outcomes.append(item["order"][0 if choice == "left" else 1] if choice in ("left", "right") else choice)
    unique(orders, "pairwise orders")
    unique(sessions, "pairwise sessions")
    require(judges[0] == judges[1], "use the same judge configuration to test order consistency")
    agreed = outcomes[0] == outcomes[1] and outcomes[0] != "abstain"
    return {"result": outcomes[0] if agreed else "unresolved",
            "consistent": agreed, "outcomes": outcomes,
            "limitations": "Order consistency is not correctness or acceptance. Recheck hard gates separately."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("digest")
    d.add_argument("rubric")
    e = sub.add_parser("evaluate")
    e.add_argument("rubric")
    e.add_argument("review")
    e.add_argument("--candidate", required=True)
    e.add_argument("--contract", required=True)
    p = sub.add_parser("pairwise")
    p.add_argument("record")
    p.add_argument("--candidate-a", required=True)
    p.add_argument("--candidate-b", required=True)
    p.add_argument("--rubric", required=True)
    args = parser.parse_args()
    try:
        if args.command == "digest":
            r = read_json(args.rubric)
            validate_rubric(r)
            print(rubric_digest(r))
            return 0
        if args.command == "evaluate":
            result = evaluate(read_json(args.rubric), read_json(args.review), args.candidate, args.contract)
            print(json.dumps(result, indent=2))
            return 0 if result["route"] == "eligible-for-review" else 1
        result = pairwise(read_json(args.record), args.candidate_a, args.candidate_b, args.rubric)
        print(json.dumps(result, indent=2))
        return 0 if result["consistent"] else 1
    except (OSError, ValueError, TypeError, KeyError) as error:
        print("Invalid JEA record: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
