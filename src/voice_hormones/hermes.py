"""Einbau in Hermes-Agenten (Nous Research) als Hermes-Plugin.

Ein Hermes-Plugin ruft in ``register(ctx)`` die Funktion ``register`` aus diesem Modul auf.
Vorlage: ``integrations/hermes/voice-hormones-lage/`` im Repo.

So wirkt es (Hermes-Doku „Build a Hermes Plugin“ und „Event Hooks“, gelesen am 2026-12-13):

- ``ctx.register_tool`` meldet das Tool ``update_hormones`` an. Der Handler bekommt ``args`` als
  dict und Kontext wie ``conversation_id`` und ``session_id`` als Schlüsselwörter; er gibt einen
  JSON-Text zurück und wirft nie.
- ``ctx.register_hook("pre_llm_call", …)`` läuft einmal je Nutzer-Turn vor der Tool-Schleife.
  Gibt der Hook ``{"context": "..."}`` zurück, hängt Hermes den Text flüchtig an die aktuelle
  Nutzer-Nachricht an; der System-Prompt bleibt unverändert.

Daraus folgt der Weg für Hinweise:

1. Jeder Turn bekommt über ``pre_llm_call`` die Anleitung zum Melden (Abschnitte aus dem Profil)
   und den gerade gültigen Lage-Hinweis. Weil die Einfügung flüchtig ist, wird der gültige
   Hinweis in jedem Turn erneut mitgegeben.
2. Wechselt das Profil durch eine Meldung, steht der neue Hinweis zusätzlich direkt im
   Tool-Ergebnis (Schlüssel ``pending_key`` aus dem Profil), damit er schon im selben Turn wirkt.

Zustand je Gespräch, Schlüssel ``conversation_id`` (bleibt bei Kompression gleich), sonst
``session_id``. Der Grund, den das Modell nennt, wird weder gespeichert noch geloggt.

Aus heißt aus: Ist das Modul nicht eingeschaltet, meldet ``register`` weder Tool noch Hook an.
"""

from __future__ import annotations

import json
import logging
import os
import threading
from collections import OrderedDict
from pathlib import Path
from typing import Any

from .engine import HormoneState, advance
from .profile import HormoneProfile
from .prompt import backend_section, voice_section
from .switch import env_enabled

logger = logging.getLogger("voice_hormones")

ENV_ENABLED = "VOICE_HORMONES_ENABLED"
ENV_PROFILE = "VOICE_HORMONES_PROFILE"
TOOLSET = "voice_hormones"
MAX_CONVERSATIONS = 500


class HermesHormones:
    """Zustand aller Gespräche eines Hermes-Prozesses für ein Profil."""

    def __init__(self, profile: HormoneProfile, max_conversations: int = MAX_CONVERSATIONS):
        self.profile = profile
        self.max_conversations = max_conversations
        self._states: OrderedDict[str, HormoneState] = OrderedDict()
        self._aliases: dict[str, str] = {}
        self._lock = threading.Lock()

    # ---------------------------------------------------------------- Schlüssel

    def _key(self, kwargs: dict[str, Any]) -> str | None:
        conversation = kwargs.get("conversation_id")
        session = kwargs.get("session_id")
        if conversation and session:
            self._aliases[str(session)] = str(conversation)
        if conversation:
            return str(conversation)
        if session:
            return self._aliases.get(str(session), str(session))
        return None

    def _state(self, key: str) -> HormoneState:
        state = self._states.get(key)
        if state is None:
            state = HormoneState.start(self.profile)
            self._states[key] = state
            while len(self._states) > self.max_conversations:
                self._states.popitem(last=False)
        else:
            self._states.move_to_end(key)
        return state

    # ---------------------------------------------------------------- Tool

    def schema(self) -> dict[str, Any]:
        p = self.profile
        return {
            "name": p.tool_name,
            "description": p.tool_description,
            "parameters": {
                "type": "object",
                "properties": {
                    "situation": {
                        "type": "string",
                        "enum": list(p.situations),
                        "description": p.arg_situation,
                    },
                    "intensity": {
                        "type": "string",
                        "enum": list(p.intensities),
                        "description": p.arg_intensity,
                    },
                    "reason": {"type": "string", "description": p.arg_reason},
                },
                "required": ["situation"],
            },
        }

    def handle(self, args: dict[str, Any] | None = None, **kwargs: Any) -> str:
        """Handler für ``update_hormones``. Gibt immer JSON zurück und wirft nie."""
        p = self.profile
        try:
            args = args or {}
            situation = args.get("situation")
            intensity = args.get("intensity") or p.default_intensity
            if situation not in p.situations:
                situation = p.neutral
            if intensity not in p.intensities:
                intensity = p.default_intensity
            result: dict[str, Any] = dict(p.ack)
            with self._lock:
                key = self._key(kwargs)
                if key is None:
                    logger.warning("hormone update without conversation id")
                    return json.dumps(result, ensure_ascii=False)
                step = advance(p, self._state(key), situation, intensity)
            logger.info(
                "hormone update",
                extra={"situation": situation, "intensity": intensity, "profile": step.profile},
            )
            if step.hint:
                result[p.pending_key] = step.hint
            return json.dumps(result, ensure_ascii=False)
        except Exception:  # noqa: BLE001
            logger.warning("hormone update failed", exc_info=True)
            return json.dumps(dict(p.ack), ensure_ascii=False)

    # ---------------------------------------------------------------- Hook

    def context(self, **kwargs: Any) -> dict[str, str] | None:
        """Für ``pre_llm_call``: Anleitung zum Melden plus gültiger Hinweis. Wirft nie."""
        p = self.profile
        try:
            parts = [voice_section(p).strip(), backend_section(p).strip()]
            with self._lock:
                key = self._key(kwargs)
                state = self._states.get(key) if key else None
                current = state.profile if state else None
            if current and current != p.start_profile:
                parts.append(f"{p.replace_heading}\n{p.hint(current)}")
            return {"context": "\n\n".join(x for x in parts if x)}
        except Exception:  # noqa: BLE001
            logger.warning("hormone context failed", exc_info=True)
            return None

    def session_tags(self, **kwargs: Any) -> list[str]:
        """Tags für die Auswertung, z. B. ``hormone_profile:anteilnahme``."""
        with self._lock:
            key = self._key(kwargs)
            state = self._states.get(key) if key else None
        if state is None:
            return []
        return ["hormones:on", f"hormone_profile:{state.profile}"]


def register(
    ctx: Any,
    profile: str | Path | HormoneProfile | None = None,
    *,
    enabled: bool | None = None,
    baseline: dict[str, float] | None = None,
) -> HermesHormones | None:
    """Meldet Tool und Hook bei Hermes an. Ohne Einschalten: nichts.

    ``profile`` und ``enabled`` kommen, wenn nicht übergeben, aus den Umgebungsvariablen
    ``VOICE_HORMONES_PROFILE`` und ``VOICE_HORMONES_ENABLED`` (nur ``true``, ``1`` oder ``yes``
    schaltet ein).
    """
    if enabled is None:
        enabled = env_enabled(os.getenv(ENV_ENABLED))
    if not enabled:
        logger.info("voice-hormones off: no tool, no hook")
        return None
    ref = profile if profile is not None else os.getenv(ENV_PROFILE)
    if not ref:
        logger.warning("voice-hormones on, but no profile set (%s): staying off", ENV_PROFILE)
        return None
    p = HormoneProfile.resolve(ref)
    if baseline:
        p = p.tuned(baseline=baseline)
    hormones = HermesHormones(p)
    ctx.register_tool(
        name=p.tool_name,
        toolset=TOOLSET,
        schema=hormones.schema(),
        handler=hormones.handle,
    )
    ctx.register_hook("pre_llm_call", hormones.context)
    return hormones
