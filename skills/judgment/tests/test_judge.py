import copy
import importlib.util
import json
from pathlib import Path
import unittest

SKILL = Path(__file__).resolve().parents[1]
REPO = SKILL.parents[1]
def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
judge = load_module("judge", SKILL / "scripts/judge.py")
check_evidence = load_module("check_evidence", REPO / "skills/workflow/scripts/check_evidence.py")

def read_file(name):
    return json.loads((SKILL / "references" / name).read_text(encoding="utf-8"))

class JudgeTests(unittest.TestCase):
    def setUp(self):
        self.rubric = read_file("default-rubric.json")
        self.record = read_file("example-review.json")
        self.pair = read_file("example-pairwise.json")

    def eval(self):
        return judge.evaluate(self.rubric, self.record, "demo-candidate-v1", "demo-contract")

    def change_rubric(self):
        self.record["rubric_digest"] = judge.rubric_digest(self.rubric)

    def second(self):
        r = copy.deepcopy(self.record["reviews"][0])
        r["reviewer"] = "other"; r["session"] = "other-session"
        self.record["reviews"].append(r)
        return r

    def compare(self):
        return judge.pairwise(self.pair, "demo-a", "demo-b", judge.rubric_digest(self.rubric))

    def test_eligible(self):
        result = self.eval()
        self.assertEqual(result["route"], "eligible-for-review")
        self.assertEqual(result["aggregate"], 75)

    def test_hard_failure_overrides_high_scores(self):
        for rating in self.record["reviews"][0]["ratings"]:
            rating["score"] = 4
        self.record["reviews"][0]["ratings"][0]["score"] = 2
        result = self.eval()
        self.assertGreater(result["aggregate"], 75)
        self.assertEqual(result["route"], "revise")

    def test_quality_below_threshold(self):
        self.rubric["quality_threshold"] = 90
        self.change_rubric()
        self.assertEqual(self.eval()["route"], "revise")

    def test_abstention(self):
        self.record["reviews"][0]["ratings"][0]["score"] = None
        result = self.eval()
        self.assertEqual(result["route"], "needs-review")
        self.assertIsNone(result["aggregate"])

    def test_quality_abstention_not_hidden(self):
        self.record["reviews"][0]["ratings"][-1]["score"] = None
        self.assertEqual(self.eval()["route"], "needs-review")

    def test_reported_only_not_observed(self):
        self.record["evidence"][0]["status"] = "reported"
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_missing_evidence_ref(self):
        self.record["reviews"][0]["ratings"][0]["evidence_ids"] = ["missing"]
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_stale_evidence(self):
        self.record["evidence"][0]["candidate"] = "old"
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_changed_candidate(self):
        self.record["candidate"] = "stale"
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_changed_rubric(self):
        self.rubric["quality_threshold"] = 80
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_duplicate_record(self):
        self.record["reviews"][0]["ratings"].append(self.record["reviews"][0]["ratings"][0])
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_incomplete_record(self):
        self.record["reviews"][0]["ratings"].pop()
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_gate_disagreement(self):
        self.second()["ratings"][0]["score"] = 2
        self.assertEqual(self.eval()["route"], "needs-review")

    def test_large_quality_disagreement(self):
        self.second()["ratings"][-1]["score"] = 1
        self.assertEqual(self.eval()["route"], "needs-review")

    def test_independent_required(self):
        self.rubric["require_independent"] = True
        self.change_rubric()
        self.assertEqual(self.eval()["route"], "needs-review")

    def test_declared_independent(self):
        self.rubric["require_independent"] = True
        self.rubric["min_reviews"] = 2
        self.change_rubric()
        self.record["reviews"][0]["method"] = "independent"
        self.second()["method"] = "independent"
        self.assertEqual(self.eval()["route"], "eligible-for-review")

    def test_reviewer_id_reuse(self):
        self.second()["reviewer"] = self.record["reviews"][0]["reviewer"]
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_bool_not_score(self):
        self.record["reviews"][0]["ratings"][0]["score"] = True
        with self.assertRaises(judge.InvalidRecord):
            self.eval()

    def test_pairwise_order_remapping(self):
        self.assertEqual(self.compare()["result"], "demo-a")

    def test_pairwise_position_bias(self):
        self.pair["passes"][1]["choice"] = "left"
        self.assertEqual(self.compare()["result"], "unresolved")

    def test_pairwise_tie(self):
        for p in self.pair["passes"]:
            p["choice"] = "tie"
        self.assertEqual(self.compare()["result"], "tie")

    def test_pairwise_abstention(self):
        self.pair["passes"][1]["choice"] = "abstain"
        self.assertEqual(self.compare()["result"], "unresolved")

    def test_pairwise_one_sided_evidence(self):
        self.pair["passes"][0]["evidence_ids"] = ["A1"]
        with self.assertRaises(judge.InvalidRecord):
            self.compare()

    def test_pairwise_same_order(self):
        self.pair["passes"][1]["order"] = self.pair["passes"][0]["order"]
        with self.assertRaises(judge.InvalidRecord):
            self.compare()

    def test_jea_certificate_gate(self):
        contract={"contract_id":"c","acceptance_checks":[{"id":"jea-review","required":True,"result":"passed"}]}
        cert={"contract_id":"c","candidate_digest":"candidate","overall_status":"passed","checks":[{"check_id":"jea-review","result":"passed","tool":"judge","command":"judge evaluate","evidence":["review.json"]}]}
        self.assertTrue(check_evidence.check(contract,cert,"candidate"))
        cert["judgment_review"]={"rubric_digest":"sha256:"+"a"*64,"candidate_digest":"candidate","route":"eligible-for-review","review_artifact":"review.json","decision_artifact":"decision.json"}
        self.assertFalse(check_evidence.check(contract,cert,"candidate"))
        cert["judgment_review"]["route"]="needs-review"
        self.assertTrue(check_evidence.check(contract,cert,"candidate"))
        cert["judgment_review"]["route"]="eligible-for-review"
        cert["judgment_review"]["candidate_digest"]="stale"
        self.assertTrue(check_evidence.check(contract,cert,"candidate"))

if __name__ == "__main__":
    unittest.main()
