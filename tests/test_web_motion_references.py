"""Guard against losing the real 3D workflow and interactive library routes."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class WebMotionReferences(unittest.TestCase):
    def test_actual_geometry_contract(self):
        for name in ("frontend", "graphics-rendering"):
            skill = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Actual 3D product rotation", skill)
            for term in ("genuine geometry", "front, side and rear", "fallback", "prefers-reduced-motion", "Anime.js"):
                self.assertIn(term, skill, name)
            recipe = (ROOT / "skills" / name / "references" / "implementation.md").read_text(encoding="utf-8")
            self.assertIn("animejs/adapters/three", recipe)
            self.assertIn("radians", recipe)

    def test_frontend_library_routes(self):
        source = (ROOT / "skills/frontend/references/sources.md").read_text(encoding="utf-8")
        for term in ("animejs.com", "threejs.org", "vuejs.org", "tanstack.com/table", "zod.dev", "sortablejs.github.io", "leafletjs.com", "cypress.io", "swiperjs.com", "day.js.org"):
            self.assertIn(term, source)
        workflow = (ROOT / "skills/workflow/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("frontend + graphics-rendering + ui-design", workflow)

if __name__ == "__main__":
    unittest.main()
