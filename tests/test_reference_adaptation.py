import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReferenceAdaptationTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_workflow_requires_semantic_adaptation(self):
        text = self.read("skills/workflow/SKILL.md")
        for marker in [
            "Reference-to-target adaptation protocol",
            "Recover the behavior contract",
            "Choose a port route",
            "Literal transpilation is not a goal",
            "Verify the transformed result",
        ]:
            self.assertIn(marker, text)

    def test_visual_sources_are_pinned_and_rights_qualified(self):
        text = self.read("skills/graphics-rendering/references/sources.md")
        for revision in [
            "d23a8b4b6415ba8df3516a37d379c076c5343e28",
            "78cb6ccb0b9987bb60a88b14ccbd13a9e6e8ab2a",
            "68bdd740037a11c639f8b91fd775949c71d718d0",
            "c733c38a043009b873cb9a6062c0defa9c70ee7d",
        ]:
            self.assertIn(revision, text)
        self.assertIn("no recognized top-level license file", text)
        self.assertIn("shader ancestry", text)

    def test_standalone_adversarial_skill_carries_assurance_schema(self):
        gates = self.read("skills/adversarial-testing/references/quality-gates.md")
        schema = ROOT / "skills/adversarial-testing/references/assurance-record.schema.json"
        self.assertIn("[assurance-record.schema.json](assurance-record.schema.json)", gates)
        self.assertTrue(schema.is_file())


if __name__ == "__main__":
    unittest.main()
