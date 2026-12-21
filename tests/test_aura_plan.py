"""Deterministic campaign planner regressions; no real faults executed."""
import importlib.util
from pathlib import Path
import unittest
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
AURA = ROOT / "skills/adversarial-testing/scripts/aura_plan.py"
COPY = ROOT / "skills/workflow/scripts/aura_plan.py"
spec = importlib.util.spec_from_file_location("aura_plan", AURA)
aura = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aura)


def probe(id, **overrides):
    result = dict(id=id, invariant="I1", method="state-machine", required=False,
                  impact=3, weakness=3, exposure=3, cost=1, status="planned")
    result.update(overrides)
    return result


def campaign(*probes, budget=2):
    return dict(candidate_identity="candidate-1", contract_id="contract-1", budget=budget, probes=list(probes))


class AuraPlanTests(unittest.TestCase):
    def test_required_first_and_risk_order(self):
        r = aura.plan(campaign(probe("optional", impact=5), probe("required", required=True, impact=1), probe("lower", impact=1)))
        self.assertEqual(r["selected"], ["required", "optional"])
        self.assertEqual(r["unresolved_mandatory"], ["required"])
        self.assertEqual(r["acceptance"], "not-evaluated")

    def test_insufficient_budget_blocks_discretionary(self):
        r = aura.plan(campaign(probe("mandatory", required=True, cost=3), probe("optional")))
        self.assertEqual(r["selected"], [])
        self.assertEqual(r["route"], "needs-evidence-or-budget")

    def test_counterexample_stops_plan(self):
        r = aura.plan(campaign(probe("defect", status="counterexample", evidence_id="E1"), probe("pending", required=True)))
        self.assertEqual(r["route"], "revise")
        self.assertEqual(r["selected"], [])

    def test_inconclusive_harness_cannot_pass(self):
        r = aura.plan(campaign(probe("bad-oracle", required=True, status="invalid-harness", reason="negative control survived"), probe("optional")))
        self.assertEqual(r["route"], "needs-evidence-or-budget")
        self.assertEqual(r["unresolved_mandatory"], ["bad-oracle"])

    def test_completed_result_requires_evidence(self):
        with self.assertRaises(ValueError):
            aura.plan(campaign(probe("unproven", status="survived")))
        with self.assertRaises(ValueError):
            aura.plan(campaign(probe("dup"), probe("dup")))
        with self.assertRaises(ValueError):
            aura.plan(campaign(probe("bool", cost=True)))

    def test_scoped_survival_is_not_acceptance(self):
        r = aura.plan(campaign(probe("observed", required=True, status="survived", evidence_id="E2")))
        self.assertEqual(r["route"], "review-record")
        self.assertEqual(r["acceptance"], "not-evaluated")

    def test_optional_lead_remains_visible(self):
        r = aura.plan(campaign(probe('flaky', status='lead', reason='one uncertain observation')))
        self.assertEqual(r['unresolved_probes'], ['flaky'])
        self.assertEqual(r['acceptance'], 'not-evaluated')

    def test_cli_and_copies(self):
        self.assertEqual(AURA.read_bytes(), COPY.read_bytes())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "campaign.json"
            path.write_text(json.dumps(campaign(probe("required", required=True))), encoding="utf-8")
            r = json.loads(subprocess.check_output([sys.executable, str(AURA), str(path)], text=True))
            self.assertEqual(r["selected"], ["required"])

if __name__ == "__main__":
    unittest.main()
