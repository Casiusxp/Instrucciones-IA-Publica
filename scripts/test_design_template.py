"""Offline structure and link checks for the original portable design template."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "plantillas/proyecto/DESIGN.template.md"
GUIDE = ROOT / "docs/design-reference.md"


class DesignTemplateTest(unittest.TestCase):
    def test_design_contract_sections(self):
        text = TEMPLATE.read_text(encoding="utf-8")
        headings = set(re.findall(r"^## (.+)$", text, re.M))
        self.assertEqual(headings, {
            "Requirements and identity", "Palette and semantic tokens",
            "Typography and spacing", "Responsive layout", "Components and states",
            "Interaction, accessibility and themes", "Visual QA and approval",
        })
        for item in ("owner approval", "keyboard/IME", "contrast", "fictitious data",
                     "Do not infer functional rules", "not just screenshots"):
            self.assertIn(item, text)

    def test_reference_is_optional_and_license_distinguished(self):
        text = GUIDE.read_text(encoding="utf-8")
        for item in ("MIT license", "different license", "DESIGN.md Pro",
                     "getdesign.md license", "no copied analyses", "not a requirement"):
            self.assertIn(item, text)
        self.assertIn("https://github.com/VoltAgent/awesome-design-md", text)
        self.assertIn("990a5dcc995de6690a4af28ad65c2cad0b2eb475", text)
        for path in ("../plantillas/proyecto/DESIGN.template.md",):
            self.assertTrue((GUIDE.parent / path).is_file())

    def test_design_guides_link_to_reference(self):
        for path in (
            "guias/opcional/arquitectura-diseno.md",
            "guias/opcional/diseno-android.md",
            "docs/en/guias/opcional/arquitectura-diseno.md",
            "docs/en/guias/opcional/diseno-android.md",
        ):
            guide = ROOT / path
            if not guide.exists() and path.startswith("docs/en/"):
                continue
            text = guide.read_text(encoding="utf-8")
            refs = re.findall(r"\]\(([^ )]*docs/design-reference\.md)(?:#[^ )]+)?\)", text)
            self.assertTrue(refs, path)
            for ref in refs:
                self.assertEqual((guide.parent / ref).resolve(), GUIDE.resolve())


if __name__ == "__main__":
    unittest.main()
