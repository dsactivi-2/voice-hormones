"""Adapter: wie ein Hinweis beim jeweiligen Modell ankommt.

Gelesen in der LiveKit-Doku am 2026-12-13:

- GPT-Live (``openai/gpt-live-1``, ``openai/gpt-live-1.1``): Anweisungen lassen sich im Gespräch
  nicht ersetzen; ``duplex_session.append_instructions(text)`` hängt Entwickler-Hinweise an,
  höchstens 500 Tokens je Aufruf („OpenAI GPT-Live“, Abschnitt „Session controls“).
- Gemini Live: ``update_instructions()`` ersetzt bei ``gemini-4-live`` die Anweisungen; bei den
  anderen Gemini-Modellen (z. B. ``gemini-3.8-live``) schickt das Plugin die neuen Anweisungen
  als Modell-Turn („Gemini Live API“, Abschnitt zu Gemini 4 Live).
- Kette aus STT, LLM und TTS (auch mit Claude als LLM): ``Agent.update_instructions()`` ersetzt
  die Anweisungen für die nächste Antwort.

Jeder Adapter gibt ``True`` zurück, wenn der Hinweis angekommen ist. Er wirft nie: ein Hinweis
darf das Gespräch nicht abbrechen.
"""

from __future__ import annotations

import logging
from typing import Any, Protocol

logger = logging.getLogger("voice_hormones")


class HintAdapter(Protocol):
    async def send(self, agent: Any, hint: str) -> bool: ...


def _duplex(agent: Any) -> Any:
    try:
        return agent.duplex_session
    except (RuntimeError, AttributeError):
        return None


class GPTLiveAdapter:
    """GPT-Live 1 und 1.1: hängt den Hinweis mit ``append_instructions`` an.

    Der Hinweis sagt selbst, dass er alle früheren ersetzt (``hint_prefix`` im Profil).
    """

    async def send(self, agent: Any, hint: str) -> bool:
        duplex = _duplex(agent)
        if duplex is None:
            logger.warning("hormone hint dropped: no duplex session (kein GPT-Live?)")
            return False
        try:
            duplex.append_instructions(hint)
        except Exception:  # noqa: BLE001
            logger.warning("hormone hint failed", exc_info=True)
            return False
        return True


class InstructionsAdapter:
    """Ersetzt die Anweisungen: Grundprompt + aktueller Hinweis.

    Für Modelle, bei denen ``update_instructions`` wirklich ersetzt: ``gemini-4-live`` und die
    Kette aus STT, LLM und TTS (auch Claude). Der Grundprompt wird beim ersten Hinweis gemerkt.
    """

    def __init__(self, heading: str = "# Aktueller Lage-Hinweis") -> None:
        self.heading = heading
        self._base: str | None = None

    async def send(self, agent: Any, hint: str) -> bool:
        try:
            if self._base is None:
                self._base = str(agent.instructions)
            await agent.update_instructions(f"{self._base}\n\n{self.heading}\n{hint}")
        except Exception:  # noqa: BLE001
            logger.warning("hormone hint failed", exc_info=True)
            return False
        return True


class TurnAdapter:
    """Schickt nur den Hinweis über ``update_instructions``.

    Für Gemini-Modelle, bei denen das Plugin neue Anweisungen als Modell-Turn schickt statt sie
    zu ersetzen (z. B. ``gemini-3.8-live``). Grundprompt + Hinweis bei jedem Wechsel würde den
    ganzen Grundprompt wiederholen; der Hinweis allein wirkt wie Anhängen.
    """

    async def send(self, agent: Any, hint: str) -> bool:
        try:
            await agent.update_instructions(hint)
        except Exception:  # noqa: BLE001
            logger.warning("hormone hint failed", exc_info=True)
            return False
        return True


class ChatContextAdapter:
    """Text- und Chat-Agenten mit LiveKit: hängt den Hinweis als System-Nachricht an den Verlauf.

    Nutzt ``agent.chat_ctx`` und ``await agent.update_chat_ctx()``. Der Grundprompt bleibt
    unverändert; der Hinweis sagt selbst, dass er frühere ersetzt.
    """

    async def send(self, agent: Any, hint: str) -> bool:
        try:
            ctx = agent.chat_ctx.copy()
            ctx.add_message(role="system", content=hint)
            await agent.update_chat_ctx(ctx)
        except Exception:  # noqa: BLE001
            logger.warning("hormone hint failed", exc_info=True)
            return False
        return True


class CallbackAdapter:
    """Für Chatbots ohne LiveKit: übergibt den Hinweis an eine eigene Funktion.

    Die Funktion hängt ihn z. B. als System-Nachricht an den Verlauf des Chats an. Sie darf
    synchron oder ``async`` sein; ``agent`` wird an sie weitergegeben.
    """

    def __init__(self, fn: Any) -> None:
        self.fn = fn

    async def send(self, agent: Any, hint: str) -> bool:
        try:
            result = self.fn(agent, hint)
            if hasattr(result, "__await__"):
                await result
        except Exception:  # noqa: BLE001
            logger.warning("hormone hint failed", exc_info=True)
            return False
        return True


# Gemini-Modelle, bei denen update_instructions laut LiveKit-Doku ersetzt (Stand 2026-12-13)
GEMINI_REPLACING = frozenset({"gemini-4-live", "google/gemini-4-live"})


def gemini_adapter(model: str, heading: str = "# Aktueller Lage-Hinweis") -> HintAdapter:
    """Passender Adapter für ein Gemini-Live-Modell, z. B. ``"gemini-3.8-live"``."""
    if model in GEMINI_REPLACING:
        return InstructionsAdapter(heading)
    return TurnAdapter()


class AutoAdapter:
    """GPT-Live, wenn eine Duplex-Sitzung da ist, sonst ``InstructionsAdapter``.

    Entspricht dem Verhalten in StepSales v2 (#360). Für Gemini besser ``gemini_adapter(model)``.
    """

    def __init__(self, heading: str = "# Aktueller Lage-Hinweis") -> None:
        self._gpt = GPTLiveAdapter()
        self._replace = InstructionsAdapter(heading)

    async def send(self, agent: Any, hint: str) -> bool:
        if _duplex(agent) is not None:
            return await self._gpt.send(agent, hint)
        return await self._replace.send(agent, hint)
