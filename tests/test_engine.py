"""Rechnung: gleiches Verhalten wie StepSales v2 (#360) und Grundregeln für jedes Profil."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from voice_hormones import HormoneProfile, HormoneState, advance

HERE = Path(__file__).resolve().parent
EXAMPLES = sorted((HERE.parent / "src" / "voice_hormones" / "profiles").glob("*.toml"))
STEPSALES = HormoneProfile.load(
    HERE.parent / "src" / "voice_hormones" / "profiles" / "stepsales_de.toml"
)


def run(profile: HormoneProfile, *steps: tuple[str, str]) -> HormoneState:
    state = HormoneState.start(profile)
    for s, i in steps:
        advance(profile, state, s, i)
    return state


def test_same_results_as_stepsales_v2() -> None:
    """120 zufällige Gesprächsverläufe, aufgezeichnet mit dem Original in StepSales v2."""
    golden = json.loads((HERE / "golden_stepsales.json").read_text(encoding="utf-8"))
    for case in golden["cases"]:
        state = HormoneState.start(STEPSALES)
        for step in case:
            r = advance(STEPSALES, state, step["situation"], step["intensity"])
            assert r.profile == step["profile"]
            assert r.changed == step["changed"]
            assert (r.hint is not None) == step["hint"]
            assert state.levels == step["levels"]


@pytest.mark.parametrize(
    ("situation", "profile"),
    [
        ("neutral", "standard"),
        ("kaufsignal", "abschluss"),
        ("zeitdruck", "tempo"),
        ("gereizt", "deeskalation"),
        ("schlechte_nachricht", "anteilnahme"),
        ("endgueltiges_nein", "beenden"),
    ],
)
def test_stepsales_profile_from_start(situation: str, profile: str) -> None:
    assert run(STEPSALES, (situation, "hoch")).profile == profile


def test_rejection_values_round_like_the_original() -> None:
    s = run(STEPSALES, ("ablehnung", "mittel"))
    assert s.levels["gaba"] == pytest.approx(0.35)
    s = run(STEPSALES, ("ablehnung", "mittel"), ("ablehnung", "mittel"))
    assert s.levels["gaba"] == pytest.approx(0.525)


def test_bad_news_breaks_through_an_ending() -> None:
    s = run(STEPSALES, ("endgueltiges_nein", "mittel"), ("schlechte_nachricht", "mittel"))
    assert s.profile == "anteilnahme"
    assert s.reached == ["beenden", "anteilnahme"]


def test_terminal_profile_stays() -> None:
    s = run(STEPSALES, ("schlechte_nachricht", "mittel"), ("kaufsignal", "hoch"))
    assert s.profile == "anteilnahme"


def test_unknown_situation_raises() -> None:
    with pytest.raises(ValueError):
        advance(STEPSALES, HormoneState.start(STEPSALES), "gibt_es_nicht", "mittel")


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.stem)
def test_example_profile_basics(path: Path) -> None:
    """Jedes Beispielprofil: lädt, Werte bleiben in 0..1, jedes endgültige Profil ist erreichbar,
    und kein Hinweis ist länger als 1 500 Zeichen (unter der 500-Token-Grenze von GPT-Live)."""
    p = HormoneProfile.load(path)
    reachable: set[str] = set()
    for sit in p.situations:
        for inten in p.intensities:
            s = HormoneState.start(p)
            for _ in range(4):
                advance(p, s, sit, inten)
                assert all(0.0 <= v <= 1.0 for v in s.levels.values())
            reachable.update(s.reached)
    assert p.terminal <= reachable, f"nicht erreichbar: {p.terminal - reachable}"
    for name in p.directives:
        assert len(p.hint(name)) <= 1500
