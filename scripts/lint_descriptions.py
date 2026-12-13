"""Lint skill names and descriptions for routing quality.

The description is the trigger surface an agent router sees, so it must say
what the skill does *and* when to use it, stay within the SKILL.md spec
limits, and never collide with another skill's description (near-duplicates
destroy routing accuracy). Runs against the packaged catalogue by default;
pass a path to lint another index-shaped JSON file.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INDEX = ROOT / "src" / "agentskills" / "data" / "catalog.json"

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX = 64
DESCRIPTION_MIN = 40
DESCRIPTION_MAX = 1024


def lint_skills(skills: list[dict[str, object]]) -> list[str]:
    """Return one problem string per lint failure; empty means clean."""
    problems: list[str] = []
    seen_names: dict[str, int] = {}
    seen_descriptions: dict[str, str] = {}
    for position, skill in enumerate(skills):
        name = skill.get("name")
        description = skill.get("description")
        label = name if isinstance(name, str) and name else f"entry {position}"

        if not isinstance(name, str) or not name:
            problems.append(f"{label}: missing name")
            continue
        if len(name) > NAME_MAX or not NAME_PATTERN.match(name):
            problems.append(f"{label}: name must be lowercase-hyphenated, <= {NAME_MAX} chars")
        if name in seen_names:
            problems.append(f"{label}: duplicate name (first at entry {seen_names[name]})")
        seen_names[name] = position

        if not isinstance(description, str) or not description.strip():
            problems.append(f"{label}: missing description")
            continue
        if len(description) < DESCRIPTION_MIN:
            problems.append(
                f"{label}: description too short ({len(description)} < {DESCRIPTION_MIN} chars)"
            )
        if len(description) > DESCRIPTION_MAX:
            problems.append(
                f"{label}: description too long ({len(description)} > {DESCRIPTION_MAX} chars)"
            )
        if "use when" not in description.lower():
            problems.append(f"{label}: description has no trigger phrase ('Use when ...')")
        normalised = " ".join(description.lower().split())
        if normalised in seen_descriptions:
            problems.append(
                f"{label}: description duplicates {seen_descriptions[normalised]}"
            )
        seen_descriptions[normalised] = name
    return problems


def main(argv: list[str]) -> int:
    """Lint the given index file (or the packaged catalogue) and report."""
    path = Path(argv[1]) if len(argv) > 1 else DEFAULT_INDEX
    payload = json.loads(path.read_text(encoding="utf-8"))
    skills = payload.get("skills", [])
    problems = lint_skills(skills)
    for problem in problems:
        print(problem)
    print(f"{len(skills)} skills linted, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
