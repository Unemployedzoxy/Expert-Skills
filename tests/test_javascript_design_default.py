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

    def test_readme_mentions_policy(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("JavaScript-first web implementation", readme)

if __name__ == "__main__":
    unittest.main()
