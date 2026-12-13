"""Einbau in einem Schritt: Adapterwahl, Prompts, Schalter."""

from __future__ import annotations

from pathlib import Path

import pytest

from voice_hormones import (
    GPTLiveAdapter,
    HormoneProfile,
    InstructionsAdapter,
    TurnAdapter,
    adapter_for,
    backend_section,
    install,
    voice_section,
)

TOML = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "voice_hormones"
    / "profiles"
    / "stepsales_de.toml"
)
P = HormoneProfile.load(TOML)
BASE = "Du bist die Agentin."


@pytest.mark.parametrize(
    ("model", "kind"),
    [
        ("openai/gpt-live-1", GPTLiveAdapter),
        ("openai/gpt-live-1.1", GPTLiveAdapter),
        ("gpt-live-1.1", GPTLiveAdapter),
        ("google/gemini-3.8-live", TurnAdapter),
        ("gemini-live", TurnAdapter),
        ("gemini-4-live", InstructionsAdapter),
        ("beispiel/textmodell-x", InstructionsAdapter),
        ("openai/gpt-5", InstructionsAdapter),
    ],
)
def test_adapter_from_model_id(model: str, kind: type) -> None:
    assert isinstance(adapter_for(model), kind)


def test_off_changes_nothing() -> None:
    kit = install(TOML, model="openai/gpt-live-1.1", enabled=False)
    assert kit.voice_instructions(BASE) == BASE
    assert kit.backend_instructions(BASE) == BASE
    assert kit.tools == [] and kit.session_tags() == []
    kit.bind(object())  # tut nichts


def test_gpt_live_splits_voice_and_backend() -> None:
    kit = install(TOML, model="openai/gpt-live-1.1")
    assert voice_section(P) in kit.voice_instructions(BASE)
    assert backend_section(P) not in kit.voice_instructions(BASE)
    assert backend_section(P) in kit.backend_instructions(BASE)
    assert len(kit.tools) == 1
    assert kit.session_tags() == ["hormones:on", "hormone_profile:standard"]


def test_single_prompt_models_get_both_sections() -> None:
    kit = install(TOML, model="google/gemini-3.8-live")
    text = kit.voice_instructions(BASE)
    assert voice_section(P) in text and backend_section(P) in text
    assert kit.backend_instructions(BASE) == BASE


async def test_chat_context_adapter_appends_system_message() -> None:
    from livekit.agents import Agent

    from voice_hormones import ChatContextAdapter

    kit = install(TOML, model="text", adapter=ChatContextAdapter())
    agent = Agent(instructions=kit.voice_instructions(BASE), tools=list(kit.tools))
    kit.bind(agent)
    await kit.controller.report("zeitdruck", "hoch")
    last = agent.chat_ctx.items[-1]
    assert last.role == "system" and last.text_content == P.hint("tempo")
    assert agent.instructions == kit.voice_instructions(BASE)  # Grundprompt bleibt


async def test_callback_adapter_for_any_chatbot() -> None:
    from voice_hormones import CallbackAdapter

    got: list[str] = []
    kit = install(TOML, model="text", adapter=CallbackAdapter(lambda _a, h: got.append(h)))
    kit.bind(object())
    await kit.controller.report("gereizt", "hoch")
    assert got == [P.hint("deeskalation")]


def test_baseline_shifts_the_character() -> None:
    from voice_hormones import HormoneState, advance

    warm = P.tuned(baseline={"oxytocin": 0.60})
    s = HormoneState.start(warm)
    advance(warm, s, "vertrauen", "niedrig")
    assert s.profile == "waerme"  # mit Grundwert 0,40 bliebe es bei standard
    s2 = HormoneState.start(P)
    advance(P, s2, "vertrauen", "niedrig")
    assert s2.profile == "standard"
    kit = install(TOML, model="openai/gpt-live-1.1", baseline={"oxytocin": 0.60})
    assert kit.profile.baseline["oxytocin"] == 0.60
    with pytest.raises(ValueError):
        P.tuned(baseline={"serotonin": 0.5})
