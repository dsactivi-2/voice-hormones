"""Einbau in einem Schritt: ``install()`` liefert alles, was ein Agent braucht.

Beispiel (GPT-Live)::

    kit = install("hormones.toml", model="openai/gpt-live-1.1", enabled=flag)
    agent = MyAgent(instructions=kit.voice_instructions(BASE), tools=[*TOOLS, *kit.tools])
    kit.bind(agent)
    backend = kit.backend_instructions(BACKEND_BASE)  # nur GPT-Live: Prompt des Backend-Modells

Ist das Modul aus (``enabled=False``), gibt jede Methode den Grundprompt unverändert zurück,
``tools`` ist leer und ``bind`` tut nichts. Der Agent verhält sich dann genau wie ohne Paket.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from livekit.agents.llm import FunctionTool

from .adapters import GPTLiveAdapter, HintAdapter, InstructionsAdapter, gemini_adapter
from .controller import HormoneController
from .profile import HormoneProfile
from .prompt import backend_section, voice_section


def adapter_for(model: str, heading: str = "# Aktueller Lage-Hinweis") -> HintAdapter:
    """Adapter aus der Modell-ID, so wie sie im Agenten steht.

    - ``gpt-live…`` (auch ``openai/gpt-live-1.1``): ``GPTLiveAdapter``
    - ``gemini…`` (auch ``google/gemini-3.8-live``): ``gemini_adapter``
    - alles andere (Kette aus STT, LLM und TTS, z. B. mit Claude): ``InstructionsAdapter``
    """
    m = model.strip().lower()
    short = m.split("/", 1)[-1]
    if short.startswith("gpt-live"):
        return GPTLiveAdapter()
    if short.startswith("gemini"):
        return gemini_adapter(short, heading)
    return InstructionsAdapter(heading)


def is_duplex(model: str) -> bool:
    """GPT-Live trennt Sprecherin und Backend-Modell; alle anderen haben einen Prompt."""
    return model.strip().lower().split("/", 1)[-1].startswith("gpt-live")


@dataclass
class HormoneKit:
    profile: HormoneProfile | None
    model: str
    controller: HormoneController | None = None
    tools: list[FunctionTool] = field(default_factory=list)

    @property
    def enabled(self) -> bool:
        return self.controller is not None

    def voice_instructions(self, base: str) -> str:
        """Prompt der sprechenden Agentin. Ohne GPT-Live: auch der Abschnitt fürs Melden."""
        if not self.enabled or self.profile is None:
            return base
        extra = voice_section(self.profile)
        if not is_duplex(self.model):
            extra += backend_section(self.profile)
        return f"{base.rstrip()}\n{extra}"

    def backend_instructions(self, base: str) -> str:
        """Nur GPT-Live: Prompt des Backend-Modells (``responses_options`` / Delegation)."""
        if not self.enabled or self.profile is None or not is_duplex(self.model):
            return base
        return f"{base.rstrip()}\n{backend_section(self.profile)}"

    def bind(self, agent: Any) -> None:
        if self.controller is not None:
            self.controller.bind(agent)

    def session_tags(self) -> list[str]:
        """Tags fürs Gesprächsende; leer, wenn das Modul aus ist."""
        if self.controller is None:
            return []
        return ["hormones:on", *self.controller.session_tags()]


def install(
    profile: str | Path | HormoneProfile,
    *,
    model: str,
    enabled: bool = True,
    adapter: HintAdapter | None = None,
    baseline: dict[str, float] | None = None,
) -> HormoneKit:
    """Alles für ein Gespräch: Profil laden, Adapter wählen, Controller und Tool bauen.

    ``profile`` ist ein eingebautes Profil (z. B. ``"recruiting_de"``), ein Pfad zu einer
    TOML-Datei oder ein ``HormoneProfile``.

    ``model`` ist die Modell-ID des Agenten. ``adapter`` nur angeben, wenn die automatische
    Wahl nicht passt (z. B. ``ChatContextAdapter()`` für Text-Agenten). ``baseline`` verschiebt
    Grundwerte als Charakter des Agenten, z. B. ``{"oxytocin": 0.55}``. Ein Kit gilt für genau ein
    Gespräch.
    """
    if not enabled:
        return HormoneKit(profile=None, model=model)
    p = HormoneProfile.resolve(profile)
    if baseline:
        p = p.tuned(baseline=baseline)
    controller = HormoneController(p, adapter or adapter_for(model, p.replace_heading))
    return HormoneKit(profile=p, model=model, controller=controller, tools=[controller.tool()])
