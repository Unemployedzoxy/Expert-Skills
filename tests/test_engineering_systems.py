import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class EngineeringSystemsTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_shared_system_references_stay_synchronized(self):
        groups = [
            [
                "skills/workflow/references/mathematical-correctness.md",
                "skills/verification/references/mathematical-correctness.md",
                "skills/architecture/references/mathematical-correctness.md",
            ],
            [
                "skills/workflow/references/adversarial-testing.md",
                "skills/adversarial-testing/references/adversarial-testing.md",
            ],
            [
                "skills/workflow/references/jea/guide.md",
                "skills/judgment/references/guide.md",
            ],
            [
                "skills/workflow/references/jea/implementation.md",
                "skills/judgment/references/implementation.md",
            ],
            [
                "skills/workflow/references/assurance-record.schema.json",
                "skills/verification/references/assurance-record.schema.json",
            ],
        ]
        for group in groups:
            contents = [self.read(path) for path in group]
            self.assertTrue(all(value == contents[0] for value in contents[1:]), group)

    def test_assurance_schema_has_non_compensating_certification(self):
        schema = json.loads(self.read("skills/workflow/references/assurance-record.schema.json"))
        required = set(schema["required"])
        self.assertTrue({"candidate_identity", "contract_id", "mca", "aura", "jea", "decision"} <= required)
        route = schema["properties"]["decision"]["properties"]["route"]["enum"]
        self.assertIn("certified", route)
        rule = schema["allOf"][0]
        self.assertEqual(rule["if"]["properties"]["decision"]["properties"]["route"]["const"], "certified")
        then = rule["then"]["properties"]
        self.assertEqual(then["mca"]["properties"]["result"]["const"], "pass")
        self.assertEqual(then["aura"]["properties"]["unresolved_count"]["const"], 0)

    def test_readme_and_workflow_explain_all_systems(self):
        readme = self.read("README.md")
        workflow = self.read("skills/workflow/SKILL.md")
        for marker in ["Mathematical Correctness Architecture", "Adaptive Uncertainty & Reliability Assessment", "Judgment and Evidence Assessment"]:
            self.assertIn(marker, readme)
        for marker in ["MCA contracts", "AURA challenges", "JEA judges", "cannot be averaged away"]:
            self.assertIn(marker, workflow)


if __name__ == "__main__":
    unittest.main()
