"""Reine Rechnung ohne LiveKit: Abklingen, Änderung anwenden, Profil bestimmen."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

from .profile import HormoneProfile

logger = logging.getLogger("voice_hormones")


def _clamp(x: float) -> float:
    return round(min(1.0, max(0.0, x)), 4)


@dataclass
class HormoneState:
    levels: dict[str, float]
    profile: str
    hints_sent: int = 0
    # erreichte Profile in Reihenfolge, ohne Wiederholung (für Session-Tags)
    reached: list[str] = field(default_factory=list)
    # Hinweis eines endgültigen Profils, der noch nicht angekommen ist; wird erneut geschickt
    pending_hint: str | None = None

    @classmethod
    def start(cls, profile: HormoneProfile) -> HormoneState:
        return cls(levels=dict(profile.baseline), profile=profile.start_profile)


@dataclass(frozen=True)
class Step:
    """Ergebnis einer Meldung: neues Profil und ob ein Hinweis fällig ist."""

    profile: str
    changed: bool
    hint: str | None


def advance(profile: HormoneProfile, state: HormoneState, situation: str, intensity: str) -> Step:
    """Rechnet eine Meldung ein. Ändert ``state``."""
    if situation not in profile.situations or intensity not in profile.intensities:
        raise ValueError(f"unbekannte Lage oder Stärke: {situation}/{intensity}")
    sit = profile.situations[situation]
    terminal = state.profile in profile.terminal
    # eine Lage mit overrides_terminal (z. B. Anteilnahme) gilt auch nach einem endgültigen
    # Profil, aber nicht erneut, wenn es schon gilt
    breaks_through = sit.overrides_terminal and state.profile != sit.force_profile
    if terminal and not breaks_through:
        return Step(profile=state.profile, changed=False, hint=None)

    if sit.force_profile:
        state.levels = {**state.levels, **{h: _clamp(v) for h, v in sit.set_levels.items()}}
        new = sit.force_profile
    else:
        factor = profile.intensities[intensity]
        base = profile.baseline
        levels = {
            h: base[h] + (state.levels[h] - base[h]) * (1 - profile.decay) for h in profile.hormones
        }
        for h, v in sit.set_levels.items():
            levels[h] = v
        for h, d in sit.deltas.items():
            levels[h] = levels[h] + d * factor
        state.levels = {h: _clamp(v) for h, v in levels.items()}
        new = profile.profile_for(state.levels)

    if new == state.profile:
        return Step(profile=new, changed=False, hint=None)
    if new not in profile.terminal and state.hints_sent >= profile.max_hints:
        # Obergrenze: Profil bleibt, was die Sprecherin zuletzt gehört hat
        logger.info("hormone hint cap reached", extra={"profile": new})
        return Step(profile=state.profile, changed=False, hint=None)
    state.profile = new
    if new not in state.reached:
        state.reached.append(new)
    state.hints_sent += 1
    return Step(profile=new, changed=True, hint=profile.hint(new))
