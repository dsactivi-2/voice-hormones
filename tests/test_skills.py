"""Skills und Plugin-Manifeste für Coding-Agenten (ohne Netz)."""

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), path
    head = text.split("---\n", 2)[1]
    fields = {}
    for line in head.splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def test_expected_skills() -> None:
    assert [p.name for p in SKILLS] == [
        "voice-hormones-anweisungen",
        "voice-hormones-einbau",
        "voice-hormones-profil",
    ]


@pytest.mark.parametrize("skill", SKILLS, ids=lambda p: p.name)
def test_skill_frontmatter(skill: Path) -> None:
    fields = frontmatter(skill / "SKILL.md")
    assert fields["name"] == skill.name
    assert 20 < len(fields["description"]) <= 1024


def test_manifests() -> None:
    claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    codex = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert claude["name"] == codex["name"] == "voice-hormones"
    assert market["plugins"][0]["name"] == claude["name"]
    assert market["plugins"][0]["source"] == "./"
    assert codex["skills"] == "./skills/"
    version = next(
        line.split('"')[1]
        for line in (ROOT / "pyproject.toml").read_text(encoding="utf-8").splitlines()
        if line.startswith("version")
    )
    assert claude["version"] == codex["version"] == version
