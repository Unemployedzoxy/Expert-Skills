import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_security import check_url, validate, ENTRY_MARKERS, SOURCE_MARKER, KNOWN_BAD_HOST


class SecurityRegressionTests(unittest.TestCase):
    def test_canonical(self):
        self.assertIsNone(check_url("https://motion-primitives.com/docs"))
        self.assertIsNone(check_url("https://github.com/example/project/tree/main"))

    def test_bad_urls(self):
        for url in ("http://example.com", "https://user@example.com", "https://127.0.0.1",
                    "https://example.com:444", "https://" + KNOWN_BAD_HOST,
                    "https://sub." + KNOWN_BAD_HOST, "https://example.local",
                    "https://xn--example.com", "https://examπle.com", "https://localhost"):
            with self.subTest(url=url):
                self.assertIsNotNone(check_url(url))

    def test_boundaries_and_catalogue_regression(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            entry = root / "skills/example/SKILL.md"
            entry.parent.mkdir(parents=True)
            entry.write_text("\n".join(ENTRY_MARKERS), encoding="utf-8")
            catalog = root / "docs/REFERENCE_SOURCES.md"
            catalog.parent.mkdir()
            catalog.write_text(SOURCE_MARKER + "\nhttps://motion-primitives.com/docs", encoding="utf-8")
            self.assertEqual(validate(root), [])
            entry.write_text("# example", encoding="utf-8")
            catalog.write_text(SOURCE_MARKER + "\nhttps://" + KNOWN_BAD_HOST, encoding="utf-8")
            errors = "\n".join(validate(root))
            self.assertIn("missing trust-boundary statement", errors)
            self.assertIn("known incorrect reference domain", errors)
            self.assertIn("canonical Motion Primitives documentation missing", errors)

    def test_repository(self):
        self.assertEqual(validate(Path(__file__).resolve().parents[1]), [])


if __name__ == "__main__":
    unittest.main()
