# tests/test_cli.py
import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from agentskills.cli import main


def test_list_outputs_json(capsys: object) -> None:
    code = main(["list", "--json"])
    assert code == 0
    payload = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert isinstance(payload, list)


def test_route_returns_matches(capsys: object) -> None:
    code = main(["route", "migrate a database to postgres", "--top", "3", "--json"])
    assert code == 0
    payload = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert "results" in payload


def test_show_unknown_skill_returns_one(capsys: object) -> None:
    code = main(["show", "definitely-not-a-real-skill-name"])
    assert code == 1


def test_validate_reports_findings(capsys: object) -> None:
    code = main(["validate", "--json"])
    assert code in {0, 1}
    payload = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert isinstance(payload, list)


def test_export_copies_only_the_selected_domain(tmp_path: Path) -> None:
    """Export every file from one domain with its original layout and text."""
    root = Path(__file__).resolve().parents[1]
    domain = "learning-skills"
    out = tmp_path / "export"
    expected = {path.relative_to(root) for path in (root / "skills" / domain).glob("*/SKILL.md")}
    assert expected

    assert main(["export", "--root", str(root), "--out", str(out), "--domain", domain]) == 0

    assert {path.relative_to(out) for path in out.rglob("*") if path.is_file()} == expected
    for relative in expected:
        assert (out / relative).read_text(encoding="utf-8") == (root / relative).read_text(
            encoding="utf-8"
        )


def test_pack_writes_a_readable_catalogue(tmp_path: Path) -> None:
    """Check the ZIP payload independently of the CLI's success message."""
    root = Path(__file__).resolve().parents[1]
    out = tmp_path / "dist" / "agent-skills.zip"
    assert main(["pack", "--root", str(root), "--out", str(out)]) == 0

    skills = {path.relative_to(root).as_posix() for path in root.glob("skills/*/*/SKILL.md")}
    assert skills
    with ZipFile(out) as archive:
        assert archive.testzip() is None
        assert skills <= set(archive.namelist())
        sample = min(skills)
        assert archive.read(sample) == (root / sample).read_bytes()
        assert (
            archive.read("catalog.json")
            == (root / "src/agentskills/data/catalog.json").read_bytes()
        )


def test_export_requires_a_value_for_domain(tmp_path: Path) -> None:
    """A missing domain argument must not export the entire catalogue."""
    out = tmp_path / "export"
    with pytest.raises(SystemExit) as exc:
        main(["export", "--out", str(out), "--domain"])
    assert exc.value.code == 2
    assert not out.exists()
