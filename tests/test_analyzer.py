import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from readme_check.analyzer import analyze_readme


class AnalyzeReadmeTests(unittest.TestCase):
    def test_all_sections_and_badges(self) -> None:
        content = """
![build](https://img.shields.io/badge/build-passing-brightgreen)

# Project
## Installation
## Usage
## Contributing
## License
"""
        result = analyze_readme(Path("README.md"), content)

        self.assertEqual(result.missing_sections, [])
        self.assertTrue(result.has_badges)
        self.assertEqual(result.score, 100)

    def test_missing_sections_no_badges(self) -> None:
        content = """
# Project
## Usage
"""
        result = analyze_readme(Path("README.md"), content)

        self.assertIn("Usage", result.found_sections)
        self.assertIn("Installation", result.missing_sections)
        self.assertIn("Contributing", result.missing_sections)
        self.assertIn("License", result.missing_sections)
        self.assertFalse(result.has_badges)
        self.assertEqual(result.score, 20)

    def test_supports_spanish_headings(self) -> None:
        content = """
# Proyecto
## Instalación
## Uso
## Contribuir
## Licencia
"""
        result = analyze_readme(Path("README.md"), content)

        self.assertEqual(result.missing_sections, [])


if __name__ == "__main__":
    unittest.main()
