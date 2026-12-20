import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/image-generation/scripts/validate_plan.py"


def load_validator():
    spec = importlib.util.spec_from_file_location("image_plan_validator", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VALID_PLAN = {
    "schema_version": "1.0",
    "task": "inpaint",
    "brief": "Replace the background while preserving the authorized product.",
    "output": {"width": 1536, "height": 1024, "format": "png", "quantity": 2, "alpha": False},
    "rights": {"inputs_authorized": True, "identity_consent": False, "intended_use": "Product concept review"},
    "route": {"mode": "plan-only", "provider": None, "model": "unselected", "revision": None, "cost_limit": 0},
    "prompt": {
        "positive": "Black studio background, controlled rim light, preserve product geometry",
        "negative": None,
        "locked_constraints": ["product geometry", "label text"],
        "allowed_changes": ["background", "lighting"]
    },
    "inputs": [{"id": "product", "type": "product", "path": "product.png", "sha256": None}],
    "controls": [{"type": "mask", "source_id": "product", "strength": 1}],
    "reproducibility": {"seed": None, "sampler": None, "steps": None, "guidance": None},
    "evaluation": {"hard_gates": ["label unchanged"], "criteria": ["clean edge", "coherent shadow"]},
    "provenance": {"disclosure_required": True, "metadata_plan": "Retain plan and mark as concept imagery"}
}


class ImageGenerationSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator = load_validator()

    def test_valid_plan(self):
        self.assertEqual(self.validator.validate(VALID_PLAN), [])

    def test_rejects_unapproved_inputs_and_unknown_controls(self):
        plan = json.loads(json.dumps(VALID_PLAN))
        plan["rights"]["inputs_authorized"] = False
        plan["controls"][0]["source_id"] = "missing"
        errors = "\n".join(self.validator.validate(plan))
        self.assertIn("inputs_authorized must be true", errors)
        self.assertIn("source_id is unknown", errors)

    def test_schema_is_valid_json_and_matches_version(self):
        schema = json.loads((ROOT / "skills/image-generation/references/generation-plan.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["schema_version"]["const"], "1.0")
        self.assertIn("provenance", schema["required"])

    def test_reference_library_is_large_and_routed(self):
        text = (ROOT / "skills/image-generation/references/sources.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(text.count("| ["), 90)
        for heading in ("Hosted and official provider routes", "Editing, structure, identity and lighting control",
                        "Evaluation and benchmark references", "Safety, rights and provenance"):
            self.assertIn(heading, text)

    def test_skill_does_not_claim_generation_without_capability(self):
        text = (ROOT / "skills/image-generation/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("If no generator is available", text)
        self.assertIn("without claiming that an image was generated", text)
        self.assertIn("exact text/logos/diagrams", text)


if __name__ == "__main__":
    unittest.main()
