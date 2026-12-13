"""Texte aus dem Profil: Prompt-Abschnitte und Tabellen für die Anleitung."""

from __future__ import annotations

from .profile import HormoneProfile


def voice_section(profile: HormoneProfile) -> str:
    """Abschnitt für den Prompt der sprechenden Agentin (nur bei eingeschaltetem Modul)."""
    return profile.voice_section


def backend_section(profile: HormoneProfile) -> str:
    """Abschnitt für das Modell, das die Tools aufruft (bei GPT-Live das Backend-Modell).

    Bei Gemini und einer Kette aus STT, LLM und TTS ist das dasselbe Modell wie die
    Sprecherin: dann beide Abschnitte in denselben Prompt.
    """
    lines = "\n".join(f"  - {s.name}: {s.text}" for s in profile.situations.values())
    return profile.backend_section.replace("{situations}", lines)


def _dec(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _delta(x: float) -> str:
    return f"{x:+.2f}".replace(".", ",") if x else "–"


def guide_tables(profile: HormoneProfile) -> str:
    """Tabellen zu Hormonen, Lagen und Profilen, z. B. für die Doku eines Agenten."""
    hs = profile.hormones
    base = "\n".join(
        [
            "| Hormon | Bedeutung | Grundwert |",
            "| --- | --- | --- |",
            *[f"| `{h}` | {profile.meaning[h]} | {_dec(profile.baseline[h])} |" for h in hs],
        ]
    )
    rows = [
        "| Lage | Wann melden | " + " | ".join(hs) + " |",
        "| --- | --- | " + " | ".join("---" for _ in hs) + " |",
    ]
    for s in profile.situations.values():
        if s.force_profile:
            vals = [f"={_dec(s.set_levels[h])}" if h in s.set_levels else "–" for h in hs]
        else:
            vals = [_delta(s.deltas.get(h, 0.0)) for h in hs]
        rows.append(f"| `{s.name}` | {s.text} | " + " | ".join(vals) + " |")
    prof = [
        "| Reihenfolge | Profil | Bedingung | Hinweis an die Sprecherin |",
        "| --- | --- | --- | --- |",
    ]
    i = 0
    for s in profile.situations.values():
        if s.force_profile and s.overrides_terminal:
            prof.append(
                f"| {i} | `{s.force_profile}` | Lage `{s.name}` | "
                f"{profile.directives[s.force_profile]} |"
            )
    for i, rule in enumerate(profile.rules, start=1):
        prof.append(
            f"| {i} | `{rule.profile}` | {rule.condition_text()} | "
            f"{profile.directives[rule.profile]} |"
        )
    return f"{base}\n\n" + "\n".join(rows) + "\n\n" + "\n".join(prof) + "\n"
