"""Profil laden und prüfen; Kommandozeile."""

from __future__ import annotations

import copy
import tomllib

import pytest

from voice_hormones import HormoneProfile, ProfileError, builtin_names
from voice_hormones.__main__ import main
from voice_hormones.profile import BUILTIN_DIR

RAW = tomllib.loads((BUILTIN_DIR / "stepsales_de.toml").read_text(encoding="utf-8"))


def test_builtin_names() -> None:
    assert builtin_names() == [
        "projektmanagement_de",
        "recruiting_bs",
        "recruiting_de",
        "social_media_de",
        "stepsales_de",
        "support_de",
    ]


def test_resolve_by_name_path_and_object(tmp_path) -> None:
    p = HormoneProfile.resolve("support_de")
    assert HormoneProfile.resolve(p) is p
    assert HormoneProfile.resolve(BUILTIN_DIR / "support_de.toml").name == "support_de"
    with pytest.raises(ProfileError, match="nicht gefunden"):
        HormoneProfile.resolve("gibt_es_nicht")


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda d: d["directives"].pop("tempo"), "Hinweis fehlt"),
        (lambda d: d["rules"][-1].update(when=[["gaba", ">=", 0.5]]), "letzte Regel"),
        (
            lambda d: d["situations"]["einwand"].update(deltas={"serotonin": 0.1}),
            "unbekanntes Hormon",
        ),
        (lambda d: d["meta"].update(neutral="ruhig"), "neutral"),
        (lambda d: d["texts"].update(backend_section="ohne Platzhalter"), "{situations}"),
        (lambda d: d["meta"].update(terminal=["beenden", "nie"]), "nie"),
        (lambda d: d.pop("texts"), r"\[texts\]"),
    ],
)
def test_invalid_profiles_are_rejected(change, message: str) -> None:
    data = copy.deepcopy(RAW)
    change(data)
    with pytest.raises(ProfileError, match=message):
        HormoneProfile.from_dict(data)


def test_cli(tmp_path, capsys) -> None:
    assert main(["liste"]) == 0
    assert "recruiting_de" in capsys.readouterr().out
    target = tmp_path / "mein_agent.toml"
    assert main(["neu", "support_de", str(target)]) == 0
    assert main(["neu", "support_de", str(target)]) == 1  # überschreibt nichts
    assert main(["pruefen", str(target)]) == 0
    assert main(["simulieren", "support_de", "frust:hoch", "geloest"]) == 0
    assert main(["pruefen", "gibt_es_nicht"]) == 1
