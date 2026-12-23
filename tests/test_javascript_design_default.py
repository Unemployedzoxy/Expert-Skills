"""Regression guard for substantive JavaScript-first web delivery."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("frontend", "ui-design", "design-system", "graphics-rendering",
          "motion-graphics", "workflow", "ui-audit", "web-game")

class JavaScriptDesignDefaultTests(unittest.TestCase):
    def test_web_default_and_exceptions(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("## JavaScript-first web implementation", text)
                for requirement in ("substantive external `.js` module", "placeholder scripts",
                                    "TypeScript", "native language", "real browser check",
                                    "reduced motion"):
                    self.assertIn(requirement, text)

    def test_plain_website_request_includes_research_and_interaction(self):
        for name in SKILLS + ("research", "expert-bootstrap", "delivery-planning"):
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                section = text.split("## First pass for website work", 1)[1].split("## Plan-first", 1)[0]
                stages = ("Plan the search.", "Investigate at task time.", "Show what changed.",
                          "Design the interaction.", "Build and test it now.")
                positions = [section.index(stage) for stage in stages]
                self.assertEqual(positions, sorted(positions))
                for marker in ("three relevant live examples", "implementation source",
                               "without claiming live research", "loaded external `.js`",
                               "desktop and phone widths", "reduced-motion", "no-script"):
                    self.assertIn(marker, section)

    def test_readme_mentions_policy(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("JavaScript-first web implementation", readme)

if __name__ == "__main__":
    unittest.main()
