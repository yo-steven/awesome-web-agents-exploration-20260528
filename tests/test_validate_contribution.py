import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
from validate_contribution import normalize_markdown_line, normalize_section, detect_section, REQUIRED_BODY_SECTIONS, ALLOWED_SECTIONS, ITEM_LINE_RE

class TestValidateContribution(unittest.TestCase):
    def test_normalize_markdown_line(self):
        self.assertEqual(normalize_markdown_line("  Hello   World  "), "Hello World")

    def test_normalize_section(self):
        self.assertEqual(normalize_section("- Autonomous Web Agents"), "Autonomous Web Agents")
        self.assertEqual(normalize_section("* Dev Tools"), "Dev Tools")
        self.assertEqual(normalize_section("Benchmarks & Research"), "Benchmarks & Research")

    def test_detect_section_found(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write("## Section\n\n### Subsection\n\n- [Item](https://example.com) - description\n")
            f.flush()
            path = f.name
        try:
            result = detect_section(path, "- [Item](https://example.com) - description")
            self.assertEqual(result, "Subsection")
        finally:
            Path(path).unlink()

    def test_detect_section_not_found(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write("## Section\n\n- [Other](https://other.com) - other\n")
            f.flush()
            path = f.name
        try:
            result = detect_section(path, "- [Item](https://example.com) - description")
            self.assertIsNone(result)
        finally:
            Path(path).unlink()

    def test_required_body_sections_defined(self):
        self.assertIn("Section", REQUIRED_BODY_SECTIONS)
        self.assertIn("Why this belongs", REQUIRED_BODY_SECTIONS)

    def test_allowed_sections_contains(self):
        self.assertIn("Dev Tools", ALLOWED_SECTIONS)

    def test_item_line_re(self):
        match = ITEM_LINE_RE.match("- [Name](https://example.com) - Description here.")
        self.assertIsNotNone(match)
        self.assertEqual(match.group("name"), "Name")
        self.assertEqual(match.group("url"), "https://example.com")

if __name__ == '__main__':
    unittest.main()