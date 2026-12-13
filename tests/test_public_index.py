# tests/test_public_index.py
import importlib.util
import json
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]


def load_lint_module() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "lint_descriptions", ROOT / "scripts" / "lint_descriptions.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def public_index() -> dict:
    return json.loads((ROOT / "index.json").read_text(encoding="utf-8"))


def packaged_catalogue() -> dict:
    path = ROOT / "src" / "agentskills" / "data" / "catalog.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_public_index_matches_packaged_catalogue() -> None:
    index = public_index()
    catalogue = packaged_catalogue()
    assert index["skill_count"] == len(index["skills"]) == len(catalogue["skills"])
    by_name = {skill["name"]: skill for skill in catalogue["skills"]}
    for entry in index["skills"]:
        assert set(entry) == {"name", "description", "domain", "path"}
        source = by_name[entry["name"]]
        assert entry["description"] == source["description"]
        assert entry["domain"] == source["domain"]
        assert entry["path"] == f"skills/{entry['domain']}/{entry['name']}/SKILL.md"
        assert (ROOT / entry["path"]).is_file()


def test_security_pack_manifest_is_valid() -> None:
    pack = json.loads((ROOT / "packs" / "security.json").read_text(encoding="utf-8"))
    index_names = {entry["name"] for entry in public_index()["skills"]}
    assert pack["name"] == "security"
    assert pack["skill_count"] == len(pack["skills"])
    assert 10 <= len(pack["skills"]) <= 30
    names = [skill["name"] for skill in pack["skills"]]
    assert len(names) == len(set(names))
    for skill in pack["skills"]:
        assert skill["name"] in index_names
        assert (ROOT / skill["path"]).is_file()


def test_description_lint_passes_on_real_catalogue() -> None:
    lint = load_lint_module()
    assert lint.lint_skills(packaged_catalogue()["skills"]) == []
    assert lint.lint_skills(public_index()["skills"]) == []


def test_description_lint_catches_problems() -> None:
    lint = load_lint_module()
    good = {
        "name": "good-skill",
        "description": "Do a useful thing well. Use when the user asks for the thing.",
    }
    problems = lint.lint_skills(
        [
            good,
            {"name": "Bad Name", "description": good["description"]},
            {"name": "no-trigger", "description": "A description with no trigger phrase at all."},
            {"name": "too-short", "description": "Use when x."},
            {"description": "Use when the name is missing entirely from this entry."},
            {"name": "no-description"},
            dict(good),
        ]
    )
    joined = "\n".join(problems)
    assert "Bad Name: name must be lowercase-hyphenated" in joined
    assert "description duplicates good-skill" in joined
    assert "no-trigger: description has no trigger phrase" in joined
    assert "too-short: description too short" in joined
    assert "missing name" in joined
    assert "no-description: missing description" in joined
    assert "good-skill: duplicate name" in joined
