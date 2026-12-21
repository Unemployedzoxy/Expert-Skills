"""Offline regression checks for specialist depth and README source counts."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
UPGRADED = ["expert-bootstrap","delivery-planning","test-first","architecture","database","flutter","game-design","mobile-game","roblox","unity","godot","unreal","web-game","blender-3d","ai-ml","local-llm","systems","devops","qa","code-review","security","verification","adversarial-testing","debugging","performance","embedded","data-engineering","judgment","technical-writing","video-production","film-direction","ai-video-generation","video-editing","motion-graphics","video-analysis","audio-captions","ux-research","ui-audit"]
URL = re.compile(r'https?://[^\s<>()|`",]+')


class SpecialistDepthTests(unittest.TestCase):
    def test_depth_recipes_and_scenarios(self):
        for name in UPGRADED:
            with self.subTest(skill=name):
                skill = ROOT / "skills" / name
                self.assertIn("## Domain execution recipe", (skill / "SKILL.md").read_text(encoding="utf-8"))
                implementation = (skill / "references" / "implementation.md").read_text(encoding="utf-8")
                for marker in ("## Scenario acceptance check", "| Acceptance evidence |", "| Negative control |", "| Handoff |"):
                    self.assertIn(marker, implementation)
                sources = (skill / "references" / "sources.md").read_text(encoding="utf-8")
                self.assertIn("## Domain depth reference routes", sources)
                self.assertGreaterEqual(len(set(URL.findall(sources.split("## Domain depth reference routes", 1)[1]))), 3)

    def test_readme_catalog_counts(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        rows = dict(re.findall(r'^\\| \\[([a-z0-9-]+)\\]\\(skills/[^)]+\\) \\| .*? \\| \\[(\\d+)\\]\\(skills/[^)]+\\) \\|$', readme, re.M))
        skills = list((ROOT / "skills").glob("*/references/sources.md"))
        self.assertEqual(set(rows), {p.parent.parent.name for p in skills})
        total = 0
        for path in skills:
            count = len(set(URL.findall(path.read_text(encoding="utf-8"))))
            self.assertEqual(int(rows[path.parent.parent.name]), count, path.parent.parent.name)
            total += count
        self.assertIn(f"**{total}** source links", readme)

    def test_equal_priority(self):
        workflow = (ROOT / "skills/workflow/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Equal specialist priority", workflow)
