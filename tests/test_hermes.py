"""Hermes-Adapter (voice_hormones.hermes) mit einer Attrappe von Hermes' ctx, ohne Netz."""

import json
import logging
import subprocess
import sys
import tomllib
from pathlib import Path

from voice_hormones import HormoneProfile
from voice_hormones.hermes import HermesHormones, register

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "integrations" / "hermes" / "voice-hormones-lage"


class FakeCtx:
    def __init__(self) -> None:
        self.tools: dict[str, dict] = {}
        self.hooks: dict[str, list] = {}

    def register_tool(self, *, name, toolset, schema, handler, **kwargs) -> None:
        self.tools[name] = {"toolset": toolset, "schema": schema, "handler": handler}

    def register_hook(self, name, callback) -> None:
        self.hooks.setdefault(name, []).append(callback)


def test_off_registers_nothing(monkeypatch) -> None:
    monkeypatch.delenv("VOICE_HORMONES_ENABLED", raising=False)
    ctx = FakeCtx()
    assert register(ctx, "recruiting_de") is None
    assert ctx.tools == {} and ctx.hooks == {}


def test_on_without_profile_stays_off(monkeypatch) -> None:
    monkeypatch.setenv("VOICE_HORMONES_ENABLED", "true")
    monkeypatch.delenv("VOICE_HORMONES_PROFILE", raising=False)
    ctx = FakeCtx()
    assert register(ctx) is None
    assert ctx.tools == {}


def test_env_registers_tool_and_hook(monkeypatch) -> None:
    monkeypatch.setenv("VOICE_HORMONES_ENABLED", "true")
    monkeypatch.setenv("VOICE_HORMONES_PROFILE", "recruiting_bs")
    ctx = FakeCtx()
    hormones = register(ctx)
    assert hormones is not None
    tool = ctx.tools["update_hormones"]
    assert tool["toolset"] == "voice_hormones"
    params = tool["schema"]["parameters"]
    assert set(params["properties"]["situation"]["enum"]) == set(hormones.profile.situations)
    assert params["required"] == ["situation"]
    assert ctx.hooks["pre_llm_call"] == [hormones.context]


def test_hint_in_tool_result_and_every_turn_after() -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    first = h.context(session_id="s1", conversation_id="c1")
    assert p.replace_heading not in first["context"]
    assert "update_hormones" in first["context"]

    result = json.loads(
        h.handle({"situation": "zeitdruck", "intensity": "hoch"}, conversation_id="c1")
    )
    assert result[p.pending_key] == p.hint("tempo")

    # nächster Turn: Hook kennt nur die session_id, findet das Gespräch über den Alias
    later = h.context(session_id="s1")["context"]
    assert f"{p.replace_heading}\n{p.hint('tempo')}" in later

    # keine Änderung: kein neuer Hinweis im Ergebnis
    again = json.loads(
        h.handle({"situation": "zeitdruck", "intensity": "hoch"}, conversation_id="c1")
    )
    assert p.pending_key not in again


def test_conversations_are_separate() -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    h.handle({"situation": "schlechte_nachricht"}, conversation_id="a")
    assert p.hint("anteilnahme") in h.context(conversation_id="a")["context"]
    assert p.replace_heading not in h.context(conversation_id="b")["context"]
    assert h.session_tags(conversation_id="a") == ["hormones:on", "hormone_profile:anteilnahme"]
    assert h.session_tags(conversation_id="b") == []


def test_bad_input_never_raises_and_falls_back() -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    assert json.loads(h.handle(None)) == dict(p.ack)  # ohne Gesprächs-ID
    out = json.loads(h.handle({"situation": "erfunden", "intensity": "x"}, conversation_id="c"))
    assert p.pending_key not in out  # unbekannte Lage = neutral
    assert h.context() is not None


def test_reason_is_never_logged(caplog) -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    with caplog.at_level(logging.DEBUG, logger="voice_hormones"):
        h.handle({"situation": "gereizt", "reason": "GEHEIMER-GRUND-123"}, conversation_id="c")
    assert "GEHEIMER-GRUND-123" not in caplog.text
    assert all("GEHEIMER-GRUND-123" not in str(r.__dict__) for r in caplog.records)


def test_state_is_capped() -> None:
    h = HermesHormones(HormoneProfile.builtin("recruiting_de"), max_conversations=3)
    for i in range(5):
        h.handle({"situation": "interesse"}, conversation_id=f"c{i}")
    assert len(h._states) == 3


def test_hermes_module_works_without_livekit() -> None:
    code = (
        "import sys; sys.modules['livekit'] = None; sys.modules['livekit.agents'] = None;"
        "from voice_hormones.hermes import HermesHormones;"
        "from voice_hormones import HormoneProfile;"
        "HermesHormones(HormoneProfile.builtin('recruiting_bs'))"
    )
    subprocess.run([sys.executable, "-c", code], check=True)


def test_plugin_template() -> None:
    import yaml  # noqa: PLC0415

    meta = yaml.safe_load((PLUGIN / "plugin.yaml").read_text(encoding="utf-8"))
    version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "version"
    ]
    assert meta["name"] == "voice-hormones-lage"
    assert meta["version"] == version
    assert meta["provides_tools"] == ["update_hormones"]
    assert "def register(ctx)" in (PLUGIN / "__init__.py").read_text(encoding="utf-8")


def test_plugin_template_registers(monkeypatch) -> None:
    import importlib.util  # noqa: PLC0415

    monkeypatch.setenv("VOICE_HORMONES_ENABLED", "true")
    monkeypatch.setenv("VOICE_HORMONES_PROFILE", "support_de")
    spec = importlib.util.spec_from_file_location("voice_hormones_lage", PLUGIN / "__init__.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    ctx = FakeCtx()
    module.register(ctx)
    assert "update_hormones" in ctx.tools
    assert "pre_llm_call" in ctx.hooks
