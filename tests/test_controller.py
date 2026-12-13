"""Controller und Adapter mit Attrappen statt LiveKit-Sitzung. Ohne Netz."""

from __future__ import annotations

import asyncio
import logging
from pathlib import Path
from typing import Any

import pytest

from voice_hormones import (
    AutoAdapter,
    GPTLiveAdapter,
    HormoneController,
    HormoneProfile,
    InstructionsAdapter,
    TurnAdapter,
    gemini_adapter,
)

P = HormoneProfile.load(
    Path(__file__).resolve().parents[1]
    / "src"
    / "voice_hormones"
    / "profiles"
    / "stepsales_de.toml"
)


class Duplex:
    def __init__(self, fail: int = 0) -> None:
        self.appended: list[str] = []
        self.fail = fail

    def append_instructions(self, text: str) -> None:
        if self.fail:
            self.fail -= 1
            raise RuntimeError("weg")
        self.appended.append(text)


class GPTLiveAgent:
    def __init__(self, fail: int = 0) -> None:
        self._duplex = Duplex(fail)

    @property
    def duplex_session(self) -> Duplex:
        return self._duplex


class PipelineAgent:
    """Gemini oder STT-LLM-TTS: keine Duplex-Sitzung, ``update_instructions``."""

    def __init__(self) -> None:
        self.instructions = "Grundprompt"
        self.updates: list[str] = []

    @property
    def duplex_session(self) -> Any:
        raise RuntimeError("kein Duplex-Modell")

    async def update_instructions(self, text: str) -> None:
        self.updates.append(text)
        self.instructions = text


async def test_gpt_live_gets_one_append_per_change() -> None:
    c = HormoneController(P, GPTLiveAdapter())
    agent = GPTLiveAgent()
    c.bind(agent)
    await c.report("zeitdruck", "hoch")
    await c.report("zeitdruck", "hoch")  # gleiches Profil: kein zweiter Hinweis
    assert agent._duplex.appended == [P.hint("tempo")]


async def test_replace_keeps_base_and_only_the_latest_hint() -> None:
    c = HormoneController(P, InstructionsAdapter(P.replace_heading))
    agent = PipelineAgent()
    c.bind(agent)
    await c.report("zeitdruck", "hoch")
    await c.report("gereizt", "hoch")
    assert agent.updates[-1] == f"Grundprompt\n\n{P.replace_heading}\n{P.hint('deeskalation')}"
    assert P.hint("tempo") not in agent.updates[-1]


async def test_turn_adapter_sends_only_the_hint() -> None:
    c = HormoneController(P, TurnAdapter())
    agent = PipelineAgent()
    c.bind(agent)
    await c.report("zeitdruck", "hoch")
    assert agent.updates == [P.hint("tempo")]


def test_gemini_adapter_choice() -> None:
    assert isinstance(gemini_adapter("gemini-3.8-live"), TurnAdapter)
    assert isinstance(gemini_adapter("google/gemini-3.8-live"), TurnAdapter)
    assert isinstance(gemini_adapter("gemini-4-live"), InstructionsAdapter)


async def test_auto_adapter_picks_by_session() -> None:
    a, b = GPTLiveAgent(), PipelineAgent()
    c1, c2 = HormoneController(P, AutoAdapter()), HormoneController(P, AutoAdapter())
    c1.bind(a)
    c2.bind(b)
    await c1.report("zeitdruck", "hoch")
    await c2.report("zeitdruck", "hoch")
    assert a._duplex.appended and b.updates


async def test_invalid_values_fall_back_and_nothing_raises() -> None:
    c = HormoneController(P)
    result = await c.report("quatsch", "extrem")  # ohne Agent, ungültige Werte
    assert result == dict(P.ack)
    assert c.state.profile == "standard"


async def test_failed_hint_rolls_back_and_is_sent_next_time() -> None:
    c = HormoneController(P, GPTLiveAdapter())
    agent = GPTLiveAgent(fail=1)
    c.bind(agent)
    await c.report("zeitdruck", "hoch")
    assert c.state.profile == "standard" and c.state.hints_sent == 0
    await c.report("zeitdruck", "hoch")
    assert c.state.profile == "tempo" and agent._duplex.appended == [P.hint("tempo")]


async def test_terminal_hint_retried_at_once() -> None:
    c = HormoneController(P, GPTLiveAdapter())
    agent = GPTLiveAgent(fail=1)
    c.bind(agent)
    result = await c.report("endgueltiges_nein", "mittel")
    assert agent._duplex.appended == [P.hint("beenden")]
    assert P.pending_key not in result


async def test_terminal_hint_in_result_until_it_arrives() -> None:
    c = HormoneController(P, GPTLiveAdapter())
    agent = GPTLiveAgent(fail=3)
    c.bind(agent)
    result = await c.report("schlechte_nachricht", "mittel")
    assert c.state.profile == "anteilnahme"
    assert result[P.pending_key] == P.hint("anteilnahme")
    result = await c.report("neutral", "mittel")  # dritter Fehlversuch
    assert result[P.pending_key] == P.hint("anteilnahme")
    result = await c.report("neutral", "mittel")
    assert agent._duplex.appended == [P.hint("anteilnahme")]
    assert P.pending_key not in result


async def test_reports_run_one_after_another() -> None:
    c = HormoneController(P, GPTLiveAdapter())
    agent = GPTLiveAgent()
    c.bind(agent)
    await asyncio.gather(*(c.report("kaufsignal", "hoch") for _ in range(5)))
    assert agent._duplex.appended == [P.hint("abschluss")]


async def test_reason_is_never_logged(caplog: pytest.LogCaptureFixture) -> None:
    c = HormoneController(P, GPTLiveAdapter())
    c.bind(GPTLiveAgent())
    tool = c.tool()
    caplog.set_level(logging.DEBUG)
    secret = "Vater gestorben, fiktiv"
    fn = tool.__wrapped__ if hasattr(tool, "__wrapped__") else tool
    await fn(None, "schlechte_nachricht", "mittel", secret)  # type: ignore[misc]
    assert secret not in caplog.text


def test_tool_schema_lists_the_profile_values() -> None:
    from livekit.agents.llm import utils

    tool = HormoneController(P).tool()
    schema = utils.build_legacy_openai_schema(tool)["function"]["parameters"]
    assert schema["properties"]["situation"]["enum"] == list(P.situations)
    assert schema["properties"]["intensity"]["enum"] == list(P.intensities)
    assert "context" not in schema["properties"]


def test_session_tags() -> None:
    c = HormoneController(P)
    assert c.session_tags() == ["hormone_profile:standard"]
