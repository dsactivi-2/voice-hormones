"""Szenarien für den Benchmark: Format und Bezug zu den Profilen (ohne Netz)."""

import json
from pathlib import Path

import pytest

from voice_hormones import HormoneProfile, builtin_names

SZENARIEN = sorted((Path(__file__).resolve().parents[1] / "benchmark" / "szenarien").glob("*.json"))


def test_every_builtin_profile_has_scenarios() -> None:
    assert sorted(p.stem for p in SZENARIEN) == builtin_names()


@pytest.mark.parametrize("path", SZENARIEN, ids=lambda p: p.stem)
def test_scenarios_match_profile(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["profil"] == path.stem
    profile = HormoneProfile.builtin(path.stem)
    ids = [s["id"] for s in data["szenarien"]]
    assert len(ids) == len(set(ids))
    for s in data["szenarien"]:
        assert s["art"] in {"lage", "gegenprobe", "falle"}
        assert s["sprache"] in {"de", "bs"}
        assert s["verlauf"] and s["verlauf"][-1]["rolle"] == "person"
        if s["art"] == "gegenprobe":
            assert s["erwartet"] is None
        else:
            assert s["erwartet"] in profile.situations, s["id"]
