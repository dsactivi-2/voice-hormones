"""Hermes-Einstieg: meldet die Skills dieses Plugins bei Hermes an.

Claude und Codex lesen diese Datei nicht; sie nutzen die Manifeste und ``skills/`` direkt.
"""

import re
from pathlib import Path

_SKILLS = Path(__file__).resolve().parent / "skills"


def _description(text: str) -> str:
    """Liest ``description`` aus dem Frontmatter (einzeilige key: value-Zeilen)."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return ""
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip() == "description":
            return value.strip().strip("\"'")
    return ""


def register(ctx):
    if not _SKILLS.is_dir():
        raise RuntimeError(f"voice-hormones-berater: Ordner skills/ fehlt ({_SKILLS})")
    for skill_md in sorted(_SKILLS.glob("*/SKILL.md")):
        # register_skill verlangt einen pathlib.Path
        ctx.register_skill(
            skill_md.parent.name,
            skill_md,
            description=_description(skill_md.read_text(encoding="utf-8")),
        )
