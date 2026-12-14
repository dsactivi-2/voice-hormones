"""Verbindet Profil, Zustand, Tool und Adapter. Ein Controller je Gespräch.

Wer was entscheidet: Das Modell, das die Tools aufruft (bei GPT-Live das Backend-Modell),
meldet die Lage mit dem Tool. Der Code rechnet daraus die Werte und schickt bei einem
Profilwechsel genau einen Hinweis über den Adapter.

Datenschutz: Der Grund, den das Modell nennt, wird weder gespeichert noch geloggt.
"""

import asyncio
import logging
from typing import Any, Literal

from livekit.agents import RunContext, function_tool
from livekit.agents.llm import FunctionTool

from .adapters import AutoAdapter, HintAdapter
from .engine import HormoneState, advance
from .profile import HormoneProfile

logger = logging.getLogger("voice_hormones")


class HormoneController:
    def __init__(self, profile: HormoneProfile, adapter: HintAdapter | None = None) -> None:
        self.profile = profile
        self.adapter: HintAdapter = adapter or AutoAdapter(profile.replace_heading)
        self.state = HormoneState.start(profile)
        self._agent: Any = None
        # Meldungen nacheinander, damit eine Rücknahme nie eine spätere Meldung überschreibt
        self._lock = asyncio.Lock()

    def bind(self, agent: Any) -> None:
        """Den Agenten setzen, an den die Hinweise gehen (vor dem ersten Tool-Aufruf)."""
        self._agent = agent

    # ---------------------------------------------------------------- Tool

    def tool(self) -> FunctionTool:
        """Das Tool für das Modell. Name und Texte kommen aus dem Profil."""
        p = self.profile
        controller = self

        async def tool_fn(
            context: RunContext,
            situation: str,
            intensity: str = p.default_intensity,
            reason: str = "",
        ) -> dict[str, Any]:
            return await controller.report(situation, intensity)

        # Literal-Typen aus dem Profil, damit das Modell nur gültige Werte wählen kann
        tool_fn.__annotations__ = {
            "context": RunContext,
            "situation": Literal[tuple(p.situations)],  # type: ignore[valid-type]
            "intensity": Literal[tuple(p.intensities)],  # type: ignore[valid-type]
            "reason": str,
            "return": dict[str, Any],
        }
        tool_fn.__doc__ = (
            f"{p.tool_description}\n\n"
            f"Args:\n"
            f"    situation: {p.arg_situation}\n"
            f"    intensity: {p.arg_intensity}\n"
            f"    reason: {p.arg_reason}\n"
        )
        tool_fn.__name__ = p.tool_name
        return function_tool(tool_fn, name=p.tool_name)

    # ---------------------------------------------------------------- Meldung

    async def report(self, situation: str, intensity: str) -> dict[str, Any]:
        p = self.profile
        if situation not in p.situations:
            situation = p.neutral
        if intensity not in p.intensities:
            intensity = p.default_intensity
        async with self._lock:
            await self._report(situation, intensity)
            pending = self.state.pending_hint
        # bewusst ohne Inhalt: die Sprecherin soll dazu nichts sagen
        result: dict[str, Any] = dict(p.ack)
        if pending:
            # Hinweis eines endgültigen Profils kam nicht an: das Modell bekommt ihn im Ergebnis
            result[p.pending_key] = pending
        return result

    async def _report(self, situation: str, intensity: str) -> None:
        state, p = self.state, self.profile
        if state.pending_hint and await self._send(state.pending_hint):
            state.pending_hint = None
        before = (state.profile, state.hints_sent, list(state.reached), dict(state.levels))
        step = advance(p, state, situation, intensity)
        logger.info(
            "hormone update",
            extra={"situation": situation, "intensity": intensity, "profile": step.profile},
        )
        if not step.hint or await self._send(step.hint):
            if step.hint:
                state.pending_hint = None
            return
        if step.profile in p.terminal:
            # endgültig bleibt endgültig: sofort ein zweiter Versuch, sonst bei der nächsten
            # Meldung erneut und im Tool-Ergebnis
            state.pending_hint = None if await self._send(step.hint) else step.hint
            return
        # nicht angekommen: ganz zurück, damit die nächste Meldung neu rechnet
        state.profile, state.hints_sent, state.reached[:], state.levels = before

    async def _send(self, hint: str) -> bool:
        if self._agent is None:
            logger.warning("hormone hint dropped: no agent bound")
            return False
        return await self.adapter.send(self._agent, hint)

    # ---------------------------------------------------------------- Auswertung

    def session_tags(self) -> list[str]:
        """Tags für die Auswertung, z. B. ``hormone_profile:anteilnahme``."""
        return [f"hormone_profile:{self.state.profile}"]
