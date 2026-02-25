from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


SECTION_RULES = {
    "Installation": ["installation", "instalacion", "instalación", "setup"],
    "Usage": ["usage", "uso", "quick start", "quickstart", "how to use"],
    "Contributing": ["contributing", "contribuir", "contribuciones", "contribution"],
    "License": ["license", "licencia"],
}


@dataclass
class CheckResult:
    readme_path: Path
    found_sections: list[str]
    missing_sections: list[str]
    has_badges: bool

    @property
    def score(self) -> int:
        section_score = int((len(self.found_sections) / len(SECTION_RULES)) * 80)
        badge_score = 20 if self.has_badges else 0
        return section_score + badge_score


def _extract_headings(content: str) -> list[str]:
    pattern = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*$", re.MULTILINE)
    return [match.group(1).strip().lower() for match in pattern.finditer(content)]


def _has_badges(content: str) -> bool:
    first_lines = "\n".join(content.splitlines()[:30]).lower()
    return "shields.io" in first_lines or bool(re.search(r"!\[.*?\]\(.*?\)", first_lines))


def analyze_readme(readme_path: Path, content: str) -> CheckResult:
    headings = _extract_headings(content)
    found_sections: list[str] = []
    missing_sections: list[str] = []

    for section_name, aliases in SECTION_RULES.items():
        matched = any(any(alias in heading for alias in aliases) for heading in headings)
        if matched:
            found_sections.append(section_name)
        else:
            missing_sections.append(section_name)

    return CheckResult(
        readme_path=readme_path,
        found_sections=found_sections,
        missing_sections=missing_sections,
        has_badges=_has_badges(content),
    )
