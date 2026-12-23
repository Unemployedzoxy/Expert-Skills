"""Offline regression checks for instruction ordering, not model compliance."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = (
    "1. **Plan before searching.**",
    "2. **Research current directions.**",
    "3. **Inspect reference implementations.**",
    "4. **Refine the plan.**",
    "5. **List the work before starting.**",
    "6. **Execute and verify.**",
)
VISUAL_SKILLS = (
    "workflow", "expert-bootstrap", "research", "frontend", "ui-design",
    "ux-research", "design-system", "ui-audit", "accessibility", "mobile",
    "android", "ios", "flutter", "react-native",
)


class ResearchFirstTests(unittest.TestCase):
    def test_gate_order_and_standalone_evidence_lens(self):
        entries = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(entries), 52)
        for path in entries:
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("## Plan-first execution gate", text)
                self.assertIn("No website has automatic priority.", text)
                self.assertIn("Before external search, show a short provisional plan", text)
                positions = [text.index(stage) for stage in STAGES]
                self.assertEqual(positions, sorted(positions))
                self.assertIn("**Domain evidence lens:**", text)
                self.assertIn("actual authorized agent", text)
                self.assertIn("research never grants additional authority", text.lower())

    def test_task_based_selection_and_fallback(self):
        for name in VISUAL_SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("Choose sources by specialty.", text)
                self.assertIn("https://mobbin.com/discover/sites/latest", text)
                self.assertIn("https://mobbin.com/discover/apps/ios/latest", text)
                self.assertIn("If inaccessible, record the attempt", text)
                self.assertIn("not a code registry or blanket reuse license", text)
                self.assertIn("No website has automatic priority.", text)
                self.assertIn("slider inertia", text)
                self.assertIn("onboarding and navigation", text)

    def test_taste_guidance_is_bundled(self):
        for name in VISUAL_SKILLS:
            with self.subTest(skill=name):
                folder = ROOT / "skills" / name
                entry = (folder / "SKILL.md").read_text(encoding="utf-8")
                sources = (folder / "references/sources.md").read_text(encoding="utf-8")
                self.assertIn("### Taste Skill review", entry)
                self.assertIn("weakest viewport", entry)
                self.assertIn("### Taste Skill", sources)
                self.assertIn("leonxlnx/taste-skill/blob/", sources)
                self.assertIn("Copyright (c) 2026 Leonxlnx", sources)

    def test_website_design_comparison(self):
        for name in VISUAL_SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                stages = ("Start from the content.", "Compare three structural directions.",
                          "Check for repetition.", "Review the first working slice.")
                positions = [text.index(stage) for stage in stages]
                self.assertEqual(positions, sorted(positions))
                for marker in ("Each pair must differ", "If prior work is unavailable",
                               "desktop and mobile widths", "unverified"):
                    self.assertIn(marker, text)

    def test_research_brief_is_bundled_and_identical(self):
        paths = [ROOT / "skills" / skill / "references/RESEARCH_BRIEF.md"
                 for skill in ("research", "workflow")]
        self.assertEqual(paths[0].read_bytes(), paths[1].read_bytes())
        text = paths[0].read_text(encoding="utf-8")
        for marker in ("Current directions", "Reference implementation inventory",
                       "Direction and executable plan", "Execution and review",
                       "before production edits", "limited with documented fallback"):
            self.assertIn(marker, text)

    def test_visual_guidance_matches_task(self):
        for name in ("reference-catalog.md", "visual-quality.md"):
            for path in (ROOT / "skills").glob("*/references/" + name):
                with self.subTest(path=path):
                    text = path.read_text(encoding="utf-8")
                    self.assertIn("## Choose references by task and platform", text)
                    self.assertIn("No website has automatic priority.", text)
                    self.assertIn("before coding", text)


if __name__ == "__main__":
    unittest.main()
