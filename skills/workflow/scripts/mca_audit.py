#!/usr/bin/env python3
"""Strict MCA v2 contract and local artifact consistency audit; not proof."""
import argparse
import copy
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

METHODS = {"deterministic", "empirical", "formal", "semantic"}
STATUSES = {"pending", "passed", "failed", "blocked", "skipped", "not-run", "inconclusive"}
TIER = {"compact": 0, "standard": 1, "critical": 2}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def index(rows, key, name):
    need(isinstance(rows, list), name + " must be a list")
    result = {}
    for r in rows:
        need(isinstance(r, dict) and text(r.get(key)), name + " missing ID")
        need(r[key] not in result, name + " duplicate ID: " + r[key])
        result[r[key]] = r
    return result


def preflight(contract):
    need(isinstance(contract, dict), "contract must be an object")
    need(contract.get("mca_version") == "2.0", "use mca_version 2.0")
    need(text(contract.get("contract_id")) and text(contract.get("outcome")), "missing contract ID/outcome")
    need(type(contract.get("version")) is int and contract["version"] >= 1, "invalid contract version")
    risk, tier = contract.get("risk"), contract.get("assurance_tier")
    need(risk in ("low", "medium", "high", "critical") and isinstance(tier, str) and tier in TIER, "invalid risk/tier")
    need(TIER[tier] >= (2 if risk == "critical" else 1 if risk == "high" else 0), "risk tier too low")
    requirements = index(contract.get("requirements"), "id", "requirements")
    invariants = index(contract.get("invariants", []), "id", "invariants")
    need(bool(requirements), "no requirements")
    need(not (requirements.keys() & invariants.keys()), "duplicate obligation ID across requirements/invariants")
    for ident, row in requirements.items():
        need(row.get("kind") in ("objective", "semantic"), ident + ": missing objective/semantic kind")
    obligations = {**requirements, **invariants}
    for row in obligations.values():
        need(text(row.get("statement")), "empty obligation statement")
    checks = index(contract.get("acceptance_checks"), "id", "checks")
    need(bool(checks), "no checks")
    covered = set()
    for ident, row in checks.items():
        mandatory = row.get("required")
        need(type(mandatory) is bool, ident + ": required must be boolean")
        method = row.get("method")
        need(isinstance(method, str) and method in METHODS, ident + ": invalid method")
        need((method == "semantic") == (ident == "jea-review"), ident + ": semantic review must use jea-review")
        if ident == "aura-review":
            need(method in ("deterministic", "empirical"), "invalid AURA review method")
        need(text(row.get("description")) and text(row.get("oracle")) and text(row.get("expected")), ident + ": missing oracle/expected/description")
        targets = row.get("obligation_ids")
        need(isinstance(targets, list) and all(text(t) and t in obligations for t in targets), ident + ": unknown obligation")
        need(len(targets) == len(set(targets)), ident + ": duplicate mapping")
        need(bool(targets) or ident in ("aura-review", "jea-review"), ident + ": orphan check")
        control = row.get("negative_control_required")
        need(type(control) is bool, ident + ": missing control policy")
        if not control:
            need(text(row.get("control_justification")), ident + ": missing control justification")
        if mandatory and risk in ("high", "critical") and method in ("deterministic", "empirical") and ident != "aura-review":
            need(control, ident + ": high-risk objective check needs negative control")
        need(row.get("result", "pending") in STATUSES, ident + ": invalid result")
        if mandatory and ident != "aura-review":
            for target in targets:
                kind = requirements[target]["kind"] if target in requirements else "objective"
                need((kind == "semantic") == (method == "semantic"), ident + ": obligation kind/method mismatch for " + target)
                covered.add(target)
    need(covered == set(obligations), "uncovered mandatory obligations: " + ", ".join(sorted(set(obligations) - covered)))
    for ident, row in obligations.items():
        if "acceptance_check" in row:
            cid = row["acceptance_check"]
            need(text(cid) and cid in checks and checks[cid]["required"] and ident in checks[cid]["obligation_ids"], ident + ": conflicting acceptance_check mapping")
    if tier != "compact":
        for ident in ("aura-review", "jea-review"):
            need(ident in checks and checks[ident]["required"], "missing mandatory " + ident)
    return checks


def freeze(contract):
    preflight(contract)
    frozen = copy.deepcopy(contract)
    frozen.pop("candidate_revision", None)
    for row in frozen["acceptance_checks"]:
        row.pop("result", None)
    raw = json.dumps(frozen, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def hash_files(root, artifacts):
    need(isinstance(artifacts, list) and bool(artifacts), "missing artifact hashes")
    root = root.resolve(strict=True)
    need(root.is_dir(), "evidence root must be directory")
    paths = set()
    for item in artifacts:
        need(isinstance(item, dict), "invalid artifact record")
        name, expected = item.get("path"), item.get("sha256")
        need(text(name) and isinstance(expected, str) and re.fullmatch("[0-9a-f]{64}", expected), "invalid artifact path/hash")
        rel = PurePosixPath(name)
        need(not rel.is_absolute() and ".." not in rel.parts and str(rel) == name and "\\" not in name and ":" not in name and bool(rel.parts), "unsafe artifact path")
        need(name not in paths, "duplicate artifact path")
        for i in range(1, len(rel.parts) + 1):
            need(not root.joinpath(*rel.parts[:i]).is_symlink(), "symlink artifact excluded")
        target = root.joinpath(*rel.parts)
        need(target.is_file() and target.resolve().is_relative_to(root), "missing/out-of-root artifact: " + name)
        sha = hashlib.sha256()
        with target.open("rb") as handle:
            for chunk in iter(lambda: handle.read(65536), b""):
                sha.update(chunk)
        need(sha.hexdigest() == expected, "artifact hash mismatch: " + name)
        paths.add(name)
    return paths


def verify(contract, cert, candidate, frozen_digest, root):
    checks = preflight(contract)
    need(text(candidate) and freeze(contract) == frozen_digest, "contract changed or frozen digest mismatch")
    need(isinstance(cert, dict) and text(cert.get("certificate_id")) and text(cert.get("scope_statement")), "invalid certificate")
    need(cert.get("contract_id") == contract["contract_id"] and type(cert.get("contract_version")) is int and cert["contract_version"] == contract["version"] and cert.get("contract_digest") == frozen_digest, "certificate contract identity mismatch")
    need(cert.get("candidate_digest") == candidate, "certificate candidate mismatch")
    if "candidate_revision" in contract:
        need(contract["candidate_revision"] == candidate, "contract candidate mismatch")
    need(cert.get("overall_status") == "passed" and not cert.get("risk_exceptions"), "certificate is not unqualified passed")
    observed = index(cert.get("checks"), "check_id", "certificate checks")
    need(observed.keys() == checks.keys(), "missing or unknown certificate checks")
    positive_paths = {}
    formal_paths = []
    for ident, row in checks.items():
        result = observed[ident]
        status = result.get("result")
        need(isinstance(status, str) and status in STATUSES - {"pending"} and status == row.get("result"), ident + ": inconsistent check status")
        need(result.get("candidate_digest") == candidate and result.get("contract_digest") == frozen_digest, ident + ": stale check identity")
        if row["required"]:
            need(status == "passed", ident + ": mandatory check not passed")
        if status == "passed":
            need(all(text(result.get(k)) for k in ("tool", "tool_version", "command", "observed")), ident + ": incomplete observed result")
            paths = hash_files(root, result.get("artifact_hashes"))
            evidence = result.get("evidence")
            need(isinstance(evidence, list) and all(text(v) for v in evidence) and len(evidence) == len(paths) and set(evidence) == paths, ident + ": evidence path/hash mismatch")
            positive_paths[ident] = paths
            if row["negative_control_required"]:
                control = result.get("negative_control")
                need(isinstance(control, dict) and control.get("result") == "rejected", ident + ": missing/rejected negative control")
                need(not (paths & hash_files(root, control.get("artifact_hashes"))), ident + ": control and positive paths overlap")
            if row["method"] == "formal":
                formal_paths.append(paths)
    proof = cert.get("formal_proof")
    if formal_paths or (isinstance(proof, dict) and proof.get("performed") is True):
        need(bool(formal_paths) and isinstance(proof, dict) and proof.get("performed") is True, "unsupported formal proof claim")
        need(all(text(proof.get(k)) for k in ("tool", "tool_version", "model", "artifact")) and isinstance(proof.get("assumptions"), list) and all(text(a) for a in proof["assumptions"]), "formal proof metadata missing")
        need(all(proof["artifact"] in paths for paths in formal_paths), "formal proof artifact not hashed")
    if "aura-review" in positive_paths or cert.get("aura_record") is not None:
        aura = cert.get("aura_record")
        need(isinstance(aura, dict) and aura.get("candidate_digest") == candidate and aura.get("contract_digest") == frozen_digest and aura.get("result") == "pass" and type(aura.get("unresolved_count")) is int and aura["unresolved_count"] == 0 and text(aura.get("artifact")) and aura["artifact"] in positive_paths.get("aura-review", set()), "AURA record unresolved or unbound")
    if "jea-review" in positive_paths or cert.get("judgment_review") is not None:
        jea = cert.get("judgment_review")
        need(isinstance(jea, dict) and jea.get("candidate_digest") == candidate and jea.get("route") == "eligible-for-review", "JEA record unresolved or unbound")
        need(isinstance(jea.get("rubric_digest"), str) and re.fullmatch("sha256:[0-9a-f]{64}", jea["rubric_digest"]), "invalid JEA rubric digest")
        need(all(text(jea.get(k)) and jea[k] in positive_paths.get("jea-review", set()) for k in ("review_artifact", "decision_artifact")), "JEA artifact not hashed")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    f = sub.add_parser("freeze")
    f.add_argument("contract", type=Path)
    v = sub.add_parser("verify")
    v.add_argument("contract", type=Path)
    v.add_argument("certificate", type=Path)
    v.add_argument("--candidate", required=True)
    v.add_argument("--contract-digest", required=True)
    v.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    try:
        contract = load(args.contract)
        if args.mode == "freeze":
            print(freeze(contract))
        else:
            verify(contract, load(args.certificate), args.candidate, args.contract_digest, args.root)
            print("MCA record and artifact consistency passed; truth, proof and acceptance not evaluated.")
        return 0
    except (ValueError, OSError, TypeError, AttributeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
