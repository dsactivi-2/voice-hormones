"""Plugin für Coding-Agenten: Skills, Manifeste und Marktplätze (ohne Netz)."""

import json
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "voice-hormones"
SKILLS = sorted(p for p in (PLUGIN / "skills").iterdir() if p.is_dir())


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), path
    fields = {}
    for line in text.split("---\n", 2)[1].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def test_expected_skills() -> None:
    assert [p.name for p in SKILLS] == [
        "voice-hormones-anweisungen",
        "voice-hormones-einbau",
        "voice-hormones-hermes",
        "voice-hormones-profil",
    ]


@pytest.mark.parametrize("skill", SKILLS, ids=lambda p: p.name)
def test_skill_frontmatter(skill: Path) -> None:
    fields = frontmatter(skill / "SKILL.md")
    assert fields["name"] == skill.name
    assert 20 < len(fields["description"]) <= 1024


def test_manifests_and_versions() -> None:
    claude = load(PLUGIN / ".claude-plugin" / "plugin.json")
    portable = load(PLUGIN / "plugin.json")
    version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "version"
    ]
    assert claude["name"] == portable["name"] == "voice-hormones"
    assert claude["version"] == portable["version"] == version
    assert portable["$schema"].endswith("/1.0.0/plugin.schema.json")
    interface = portable["extensions"]["com.openai"]["interface"]
    assert isinstance(interface["defaultPrompt"], list)


def test_claude_marketplace() -> None:
    entry = load(ROOT / ".claude-plugin" / "marketplace.json")["plugins"][0]
    assert entry["name"] == "voice-hormones"
    assert (ROOT / entry["source"]).resolve() == PLUGIN


def test_codex_marketplace() -> None:
    entry = load(ROOT / ".agents" / "plugins" / "marketplace.json")["plugins"][0]
    assert entry["name"] == "voice-hormones"
    assert entry["source"]["source"] == "local"
    assert entry["source"]["path"].startswith("./")
    assert (ROOT / entry["source"]["path"]).resolve() == PLUGIN
    assert entry["policy"]["installation"] in {"AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"}
    assert entry["policy"]["authentication"] == "ON_INSTALL"
    assert entry["category"]
