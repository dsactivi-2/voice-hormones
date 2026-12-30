"""Prüft das Plugin ohne Abhängigkeiten: Manifeste, Versionen, Frontmatter, Verweise.

Aufruf aus dem Repo-Wurzelordner: python3 tests/check.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{path.relative_to(ROOT)}: kein Frontmatter")
        return {}
    out: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if line.startswith((" ", "\t")) or ":" not in line:
            errors.append(f"{path.relative_to(ROOT)}: Frontmatter-Zeile ist kein einzeiliges key: value")
            continue
        key, _, value = line.partition(":")
        out[key.strip()] = value.strip().strip("'\"")
    return out


claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
agents = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
for key in ("name", "version", "description"):
    if claude.get(key) != agents.get(key):
        errors.append(f"{key} unterscheidet sich zwischen .claude-plugin/plugin.json und plugin.json")
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", claude.get("name", "")):
    errors.append("Plugin-Name ist nicht kebab-case")
if f"## [{claude.get('version')}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
    errors.append("CHANGELOG.md hat keinen Abschnitt für die aktuelle Version")

hermes = (ROOT / "plugin.yaml").read_text(encoding="utf-8")
for key in ("name", "version"):
    if not re.search(rf"^{key}: {re.escape(str(claude.get(key)))}$", hermes, re.M):
        errors.append(f"plugin.yaml: {key} passt nicht zu den Manifesten")
if "def register(ctx)" not in (ROOT / "__init__.py").read_text(encoding="utf-8"):
    errors.append("__init__.py ohne register(ctx): Hermes lädt das Plugin nicht")
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
if [p.get("name") for p in market.get("plugins", [])] != [claude.get("name")]:
    errors.append(".claude-plugin/marketplace.json: Plugin-Eintrag passt nicht zum Manifest")

skills: set[str] = set()
for skill_md in sorted(ROOT.glob("skills/*/SKILL.md")):
    fm = frontmatter(skill_md)
    name = skill_md.parent.name
    if fm.get("name") != name:
        errors.append(f"skills/{name}: name im Frontmatter passt nicht zum Ordner")
    if len(fm.get("description", "")) < 40:
        errors.append(f"skills/{name}: description fehlt oder ist zu kurz")
    skills.add(name)

agent_names: set[str] = set()
for agent_md in sorted(ROOT.glob("agents/*.md")):
    fm = frontmatter(agent_md)
    if fm.get("name") != agent_md.stem:
        errors.append(f"agents/{agent_md.name}: name im Frontmatter passt nicht zur Datei")
    if "<example>" not in fm.get("description", ""):
        errors.append(f"agents/{agent_md.name}: description ohne <example>")
    agent_names.add(agent_md.stem)

# Jeder im Text genannte Skill oder Agent muss es im Plugin geben.
known = skills | agent_names
pattern = re.compile(r"`((?:voice-hormones|hormon-berater)-?[a-z-]*)`")
outside = {"voice-hormones", "voice-hormones-lage", "voice-hormones-berater"}  # Paket, Hermes-Plugin, dieses Plugin
docs = [p for p in ROOT.glob("docs/*.md")]
for md in [*ROOT.glob("skills/**/*.md"), *ROOT.glob("agents/*.md"), ROOT / "README.md", ROOT / "AGENTS.md", *docs]:
    for ref in pattern.findall(md.read_text(encoding="utf-8")):
        if ref not in known and ref not in outside:
            errors.append(f"{md.relative_to(ROOT)}: Verweis auf unbekannten Baustein `{ref}`")

# Relative Links in README, AGENTS und docs müssen auf vorhandene Dateien zeigen.
for md in [ROOT / "README.md", ROOT / "AGENTS.md", *ROOT.glob("docs/**/*.md"), *ROOT.glob("skills/**/SKILL.md")]:
    for target in re.findall(r"\]\(([^)#]+?)(?:#[^)]*)?\)", md.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("mailto:"):
            continue
        if not (md.parent / target).exists():
            errors.append(f"{md.relative_to(ROOT)}: Link zeigt ins Leere: {target}")
if (ROOT / "CLAUDE.md").read_text(encoding="utf-8").strip() != "@AGENTS.md":
    errors.append("CLAUDE.md muss genau @AGENTS.md enthalten")

if errors:
    print("\n".join(sorted(set(errors))), file=sys.stderr)
    raise SystemExit(1)
print(f"OK: {claude['name']} {claude['version']} – {len(skills)} Skills, {len(agent_names)} Agent")
