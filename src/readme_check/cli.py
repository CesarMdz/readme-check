from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable

from readme_check.analyzer import CheckResult, analyze_readme


def find_readme(path: Path) -> Path | None:
    if path.is_file():
        return path
    if not path.exists() or not path.is_dir():
        return None

    for candidate in ("README.md", "readme.md", "README.MD", "Readme.md"):
        candidate_path = path / candidate
        if candidate_path.exists():
            return candidate_path

    for child in path.iterdir():
        if child.is_file() and child.stem.lower() == "readme":
            return child

    return None


def _build_suggestions(result: CheckResult) -> Iterable[str]:
    for section in result.missing_sections:
        yield f"Add a '{section}' section."
    if not result.has_badges:
        yield "Add at least one status badge near the top of README."


def render_text(result: CheckResult) -> str:
    lines = [
        f"README: {result.readme_path}",
        f"Score: {result.score}/100",
        "",
        "Found sections:",
    ]
    if result.found_sections:
        lines.extend(f"- {section}" for section in result.found_sections)
    else:
        lines.append("- (none)")

    lines.append("")
    lines.append("Missing sections:")
    if result.missing_sections:
        lines.extend(f"- {section}" for section in result.missing_sections)
    else:
        lines.append("- (none)")

    lines.append("")
    lines.append(f"Badges: {'yes' if result.has_badges else 'no'}")

    suggestions = list(_build_suggestions(result))
    if suggestions:
        lines.append("")
        lines.append("Suggestions:")
        lines.extend(f"- {item}" for item in suggestions)

    return "\n".join(lines)


def render_json(result: CheckResult) -> str:
    payload = {
        "readme_path": str(result.readme_path),
        "score": result.score,
        "found_sections": result.found_sections,
        "missing_sections": result.missing_sections,
        "has_badges": result.has_badges,
        "suggestions": list(_build_suggestions(result)),
    }
    return json.dumps(payload, indent=2)


def render_markdown(result: CheckResult) -> str:
    lines = [
        f"# README report",
        "",
        f"- File: `{result.readme_path}`",
        f"- Score: **{result.score}/100**",
        f"- Badges: **{'yes' if result.has_badges else 'no'}**",
        "",
        "## Checklist",
    ]

    for section in result.found_sections:
        lines.append(f"- [x] {section}")
    for section in result.missing_sections:
        lines.append(f"- [ ] {section}")
    if not result.has_badges:
        lines.append("- [ ] Badge at top")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check README quality quickly.")
    parser.add_argument("path", nargs="?", default=".", help="Project path or README file")
    parser.add_argument(
        "--format",
        choices=("text", "json", "markdown"),
        default="text",
        help="Output format",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if checks are below threshold.",
    )
    parser.add_argument(
        "--min-score",
        type=int,
        default=80,
        help="Minimum passing score in strict mode (default: 80).",
    )
    args = parser.parse_args()

    target = Path(args.path).resolve()
    readme_path = find_readme(target)
    if readme_path is None:
        print(f"README not found in: {target}")
        return 2

    content = readme_path.read_text(encoding="utf-8", errors="ignore")
    result = analyze_readme(readme_path, content)

    if args.format == "json":
        output = render_json(result)
    elif args.format == "markdown":
        output = render_markdown(result)
    else:
        output = render_text(result)

    print(output)

    failed = bool(result.missing_sections or not result.has_badges or result.score < args.min_score)
    if args.strict and failed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
