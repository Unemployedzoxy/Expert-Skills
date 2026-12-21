"""Negative controls for MCA v2; synthetic records, not a proof."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/verification/scripts/mca_audit.py"
spec = importlib.util.spec_from_file_location("mca_audit", SCRIPT)
mca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mca)


class StrictMCATests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.contract = dict(mca_version="2.0", assurance_tier="compact", contract_id="C",
                             version=1, outcome="save works", risk="low",
                             requirements=[dict(id="R", statement="Save roundtrip", kind="objective")],
                             invariants=[dict(id="I", statement="State preserved")],
                             acceptance_checks=[dict(id="T", description="roundtrip", required=True,
                                  obligation_ids=["R", "I"], method="deterministic", oracle="compare state",
                                  expected="equal", negative_control_required=True, result="pending")])
        self.digest = mca.freeze(self.contract)
        self.contract["acceptance_checks"][0]["result"] = "passed"
        self.contract["candidate_revision"] = "candidate"
        positive = self.artifact("positive.log", b"synthetic equal")
        control = self.artifact("negative.log", b"synthetic rejected")
        self.cert = dict(certificate_id="certificate", scope_statement="synthetic",
                         candidate_digest="candidate", contract_id="C", contract_version=1,
                         contract_digest=self.digest, overall_status="passed",
                         checks=[dict(check_id="T", result="passed", candidate_digest="candidate",
                                      contract_digest=self.digest, tool="test", tool_version="1",
                                      command="test roundtrip", observed="equal",
                                      evidence=["positive.log"], artifact_hashes=[positive],
                                      negative_control=dict(result="rejected", artifact_hashes=[control]))])

    def artifact(self, name, content):
        (self.root / name).write_bytes(content)
        return dict(path=name, sha256=hashlib.sha256(content).hexdigest())

    def verify(self):
        return mca.verify(self.contract, self.cert, "candidate", self.digest, self.root)

    def test_valid_and_status_excluded_from_freeze(self):
        self.assertEqual(mca.freeze(self.contract), self.digest)
        self.verify()

    def test_uncovered_and_duplicate_obligations(self):
        self.contract["acceptance_checks"][0]["obligation_ids"] = ["R"]
        with self.assertRaisesRegex(ValueError, "uncovered"):
            mca.freeze(self.contract)
        self.contract["invariants"][0]["id"] = "R"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            mca.freeze(self.contract)

    def test_semantic_review_cannot_cover_objective_invariants(self):
        row = self.contract['acceptance_checks'][0]
        row['id'], row['method'] = 'jea-review', 'semantic'
        with self.assertRaisesRegex(ValueError, 'kind/method mismatch'):
            mca.freeze(self.contract)

    def test_contract_drift(self):
        self.contract["version"] = 2
        with self.assertRaisesRegex(ValueError, "contract changed"):
            self.verify()

    def test_unknown_check_and_stale_candidate(self):
        self.cert["checks"].append(dict(check_id="unknown"))
        with self.assertRaisesRegex(ValueError, "unknown"):
            self.verify()
        self.cert["checks"].pop()
        self.cert["checks"][0]["candidate_digest"] = "old"
        with self.assertRaisesRegex(ValueError, "stale"):
            self.verify()

    def test_modified_or_missing_artifact(self):
        (self.root / "positive.log").write_text("changed")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            self.verify()
        (self.root / "positive.log").unlink()
        with self.assertRaisesRegex(ValueError, "missing"):
            self.verify()

    def test_traversal(self):
        self.cert["checks"][0]["artifact_hashes"][0]["path"] = "../outside.log"
        with self.assertRaisesRegex(ValueError, "unsafe"):
            self.verify()

    def test_negative_control(self):
        self.cert["checks"][0].pop("negative_control")
        with self.assertRaisesRegex(ValueError, "negative control"):
            self.verify()

    def test_formal_without_actual_formal_check(self):
        self.cert["formal_proof"] = dict(performed=True)
        with self.assertRaisesRegex(ValueError, "unsupported formal"):
            self.verify()

    def test_required_flag_type_and_standard_gates(self):
        self.contract["acceptance_checks"][0]["required"] = 1
        with self.assertRaisesRegex(ValueError, "boolean"):
            mca.freeze(self.contract)
        self.contract["acceptance_checks"][0]["required"] = True
        self.contract["assurance_tier"] = "standard"
        with self.assertRaisesRegex(ValueError, "missing mandatory"):
            mca.freeze(self.contract)

    def test_required_status_and_risk(self):
        self.cert["checks"][0]["result"] = "not-run"
        self.contract["acceptance_checks"][0]["result"] = "not-run"
        with self.assertRaisesRegex(ValueError, "mandatory"):
            self.verify()
        self.cert["overall_status"] = "accepted-with-risk"
        with self.assertRaisesRegex(ValueError, "unqualified"):
            self.verify()

    def test_standard_aura_and_jea_cannot_be_bypassed(self):
        self.contract["assurance_tier"] = "standard"
        for ident, method in (("aura-review", "empirical"), ("jea-review", "semantic")):
            self.contract["acceptance_checks"].append(dict(id=ident, description="review", required=True,
                obligation_ids=[], method=method, oracle="review evidence", expected="resolved",
                negative_control_required=False, control_justification="process gate", result="passed"))
        self.digest = mca.freeze(self.contract)
        self.cert["contract_digest"] = self.digest
        self.cert["checks"][0]["contract_digest"] = self.digest
        for ident in ("aura-review", "jea-review"):
            paths = [ident + ".log"] if ident == "aura-review" else ["jea-review.log", "jea-decision.log"]
            hashes = [self.artifact(p, b"synthetic") for p in paths]
            self.cert["checks"].append(dict(check_id=ident, result="passed", candidate_digest="candidate",
                contract_digest=self.digest, tool="review", tool_version="1", command="inspect",
                observed="resolved", evidence=paths, artifact_hashes=hashes))
        self.cert["aura_record"] = dict(candidate_digest="candidate", contract_digest=self.digest,
            result="pass", unresolved_count=0, artifact="aura-review.log")
        self.cert["judgment_review"] = dict(candidate_digest="candidate", route="eligible-for-review",
            rubric_digest="sha256:" + "a"*64, review_artifact="jea-review.log", decision_artifact="jea-decision.log")
        self.verify()
        self.cert["aura_record"]["unresolved_count"] = 1
        with self.assertRaisesRegex(ValueError, "AURA record"):
            self.verify()
        self.cert["aura_record"]["unresolved_count"] = 0
        self.cert["judgment_review"]["route"] = "needs-review"
        with self.assertRaisesRegex(ValueError, "JEA record"):
            self.verify()

    def test_symlink(self):
        try:
            (self.root / "link.log").symlink_to(self.root / "positive.log")
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        self.cert["checks"][0]["artifact_hashes"][0]["path"] = "link.log"
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.verify()

    def test_cli_and_portable_copies(self):
        self.assertEqual(SCRIPT.read_bytes(), (ROOT / "skills/workflow/scripts/mca_audit.py").read_bytes())
        path = self.root / "contract.json"
        path.write_text(json.dumps(self.contract), encoding="utf-8")
        result = subprocess.check_output([sys.executable, str(SCRIPT), "freeze", str(path)], text=True)
        self.assertEqual(result.strip(), self.digest)

if __name__ == "__main__":
    unittest.main()
