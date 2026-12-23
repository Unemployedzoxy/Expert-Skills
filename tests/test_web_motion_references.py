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

    def test_missing_asset_sourcing(self):
        for name in ("frontend", "ui-design", "graphics-rendering", "blender-3d", "workflow", "research", "expert-bootstrap", "delivery-planning", "web-game", "ui-audit", "motion-graphics"):
            with self.subTest(skill=name):
                folder = ROOT / "skills" / name
                skill = (folder / "SKILL.md").read_text(encoding="utf-8")
                sources = (folder / "references/sources.md").read_text(encoding="utf-8")
                self.assertIn("search before modeling", skill)
                self.assertIn("Do not silently replace", skill)
                self.assertIn("https://sketchfab.com/features/free-3d-models", sources)
                self.assertIn("commercial use", sources)
                self.assertIn("measured frame times", sources)
                self.assertNotIn("or create original geometry", skill)

    def test_plain_product_brief_requires_visible_mesh(self):
        for name in ("frontend", "graphics-rendering", "workflow", "ui-design"):
            skill = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            for term in ("Physical product websites default to a real 3D viewer",
                         "CSS rotateY", "loaded mesh count", "3D blocked"):
                self.assertIn(term, skill, name)
        scripts = [(ROOT / "skills" / name / "scripts/check-product.mjs").read_bytes()
                   for name in ("frontend", "graphics-rendering")]
        self.assertEqual(*scripts)

    def test_frontend_library_routes(self):
        source = (ROOT / "skills/frontend/references/sources.md").read_text(encoding="utf-8")
        for term in ("animejs.com", "threejs.org", "vuejs.org", "tanstack.com/table", "zod.dev", "sortablejs.github.io", "leafletjs.com", "cypress.io", "swiperjs.com", "day.js.org"):
            self.assertIn(term, source)
        workflow = (ROOT / "skills/workflow/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("frontend + graphics-rendering + ui-design", workflow)

if __name__ == "__main__":
    unittest.main()
