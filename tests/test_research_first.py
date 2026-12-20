"""Offline regression checks for instruction ordering, not model compliance."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = (
    "1. **Understand the request.**",
    "2. **Research current directions.**",
    "3. **Inspect reference implementations.**",
    "4. **Plan before coding.**",
    "5. **Execute and verify.**",
)
MOBBIN_SKILLS = (
    "workflow", "expert-bootstrap", "research", "frontend", "ui-design",
    "ux-research", "design-system", "ui-audit", "accessibility", "mobile",
    "android", "ios", "flutter", "react-native",
)


class ResearchFirstTests(unittest.TestCase):
    def test_gate_order_and_standalone_evidence_lens(self):
        entries = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(entries), 51)
        for path in entries:
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("## Research-first execution gate", text)
                positions = [text.index(stage) for stage in STAGES]
                self.assertEqual(positions, sorted(positions))
                self.assertIn("**Domain evidence lens:**", text)
                self.assertIn("actual authorized agent", text)
                self.assertIn("research never grants additional authority", text.lower())

    def test_mobbin_first_and_fallback(self):
        for name in MOBBIN_SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("**First visual-discovery source: Mobbin.**", text)
                self.assertIn("https://mobbin.com/discover/sites/latest", text)
                self.assertIn("https://mobbin.com/discover/apps/ios/latest", text)
                self.assertIn("If inaccessible, record the attempt", text)
                self.assertIn("not a code registry or blanket reuse license", text)
                self.assertIn("before choosing layout", text)

    def test_research_brief_is_bundled_and_identical(self):
        paths = [ROOT / "skills" / skill / "references/RESEARCH_BRIEF.md"
                 for skill in ("research", "workflow")]
        self.assertEqual(paths[0].read_bytes(), paths[1].read_bytes())
        text = paths[0].read_text(encoding="utf-8")
        for marker in ("Current directions", "Reference implementation inventory",
                       "Direction and executable plan", "Execution and review",
                       "before production edits", "limited with documented fallback"):
            self.assertIn(marker, text)

    def test_primary_visual_guidance_matches_priority(self):
        for name in ("reference-catalog.md", "visual-quality.md"):
            for path in (ROOT / "skills").glob("*/references/" + name):
                with self.subTest(path=path):
                    text = path.read_text(encoding="utf-8")
                    self.assertIn("## Required discovery order for new or redesigned interfaces", text)
                    self.assertIn("start the external visual-discovery pass with Mobbin", text)
                    self.assertIn("before coding", text)


if __name__ == "__main__":
    unittest.main()
