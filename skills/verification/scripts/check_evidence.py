#!/usr/bin/env python3
"""Check evidence consistency; does not run project tests or establish correctness."""
import argparse
import hashlib
import json
import pathlib
import sys

def digest(root, names):
    root = root.resolve()
    entries = []
    for name in sorted(set(names)):
        rel = pathlib.PurePosixPath(name)
        if rel.is_absolute() or ".." in rel.parts or str(rel) != name or "\\" in name:
            raise ValueError("use normalized relative POSIX file paths")
        target = root.joinpath(*rel.parts)
        if not target.is_file() or not target.resolve().is_relative_to(root):
            raise ValueError("missing or out-of-root file: " + name)
        if any(root.joinpath(*rel.parts[:i]).is_symlink() for i in range(1,len(rel.parts)+1)):
            raise ValueError("symlink excluded: " + name)
        entries.append([name, hashlib.sha256(target.read_bytes()).hexdigest()])
    if not entries:
        raise ValueError("provide at least one explicit candidate file")
    manifest = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return "sha256:" + hashlib.sha256(manifest).hexdigest()

def check(contract, cert, expected):
    if contract.get("mca_version") == "2.0":
        return ["MCA v2 contract requires mca_audit.py verify; legacy checker cannot certify it"]
    errors = []
    if not expected or cert.get("candidate_digest") != expected:
        errors.append("certificate candidate does not match independently supplied identity")
    if contract.get("contract_id") != cert.get("contract_id") or not contract.get("contract_id"):
        errors.append("contract id mismatch")
    requirements = contract.get("acceptance_checks", [])
    observed = cert.get("checks", [])
    if not requirements:
        errors.append("contract has no checks")
    ids = [r.get("id") for r in requirements]
    check_ids = [r.get("check_id") for r in observed]
    if any(not i for i in ids + check_ids) or len(set(ids)) != len(ids) or len(set(check_ids)) != len(check_ids):
        errors.append("missing or duplicate check IDs")
    by_id = {r.get("check_id"): r for r in observed}
    for row in requirements:
        ident = row.get("id")
        evidence = by_id.get(ident, {})
        if row.get("required") is True:
            if row.get("result") != "passed" or evidence.get("result") != "passed":
                errors.append("mandatory check not passed: " + str(ident))
            if not evidence.get("evidence") or not evidence.get("tool") or not (evidence.get("command") or evidence.get("limitations")):
                errors.append("mandatory evidence incomplete: " + str(ident))
    judgment = cert.get("judgment_review")
    judgment_required = any(r.get("id") == "jea-review" and r.get("required") is True for r in requirements)
    if judgment_required or judgment is not None:
        if not isinstance(judgment, dict):
            errors.append("required JEA judgment record missing or invalid")
        else:
            if judgment.get("candidate_digest") != expected:
                errors.append("JEA candidate mismatch")
            if judgment.get("route") != "eligible-for-review":
                errors.append("JEA judgment unresolved or requires revision")
            digest_value = judgment.get("rubric_digest", "")
            if not isinstance(digest_value, str) or not digest_value.startswith("sha256:") or len(digest_value) != 71 or any(c not in "0123456789abcdef" for c in digest_value[7:]):
                errors.append("JEA rubric identity invalid")
            if not judgment.get("review_artifact") or not judgment.get("decision_artifact"):
                errors.append("JEA artifact paths missing")
    if cert.get("overall_status") != "passed":
        errors.append("certificate is not marked passed")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    h = sub.add_parser("digest")
    h.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    h.add_argument("files", nargs="+")
    c = sub.add_parser("check")
    c.add_argument("contract", type=pathlib.Path)
    c.add_argument("certificate", type=pathlib.Path)
    c.add_argument("--candidate", required=True)
    args = parser.parse_args()
    try:
        if args.mode == "digest":
            print(digest(args.root,args.files))
            return 0
        errors = check(json.loads(args.contract.read_text(encoding="utf-8")),json.loads(args.certificate.read_text(encoding="utf-8")),args.candidate)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print("Evidence consistency checks passed. Inspect actual evidence and review independence separately; no proof implied.")
        return 0
    except (ValueError, OSError, TypeError, AttributeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
