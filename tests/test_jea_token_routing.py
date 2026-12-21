"""Check routing precedence, safety and duplicated portable copies."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
JUDGMENT = ROOT / "skills/judgment/scripts/budget_route.py"
WORKFLOW = ROOT / "skills/workflow/scripts/budget_route.py"
spec = importlib.util.spec_from_file_location("budget_route", JUDGMENT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class BudgetRoutingTests(unittest.TestCase):
    def test_objective_and_semantic(self):
        self.assertEqual(module.route("passed"), "objective-only")
        self.assertEqual(module.route("passed", semantic=True), "compact")
        self.assertEqual(module.route("passed", required=True), "compact")

    def test_gates_dominate(self):
        self.assertEqual(module.route("failed", high_risk=True, required=True), "revise")
        for status in ("pending", "unknown"):
            self.assertEqual(module.route(status, required=True, disagreement=True), "needs-evidence")

    def test_full_route(self):
        for flag in ("high_risk", "independent", "comparison", "disagreement"):
            self.assertEqual(module.route("passed", **{flag: True}), "full")

    def test_cli_routing_is_not_acceptance(self):
        result = subprocess.check_output([sys.executable, str(JUDGMENT), '--gates', 'passed', '--required'], text=True)
        self.assertEqual(json.loads(result), {'route': 'compact', 'acceptance': 'not-evaluated'})

    def test_portable_copies(self):
        self.assertEqual(JUDGMENT.read_bytes(), WORKFLOW.read_bytes())
        for path in ("implementation.md", "guide.md"):
            self.assertEqual((ROOT / "skills/judgment/references" / path).read_bytes(),
                             (ROOT / "skills/workflow/references/jea" / path).read_bytes())

if __name__ == "__main__":
    unittest.main()
