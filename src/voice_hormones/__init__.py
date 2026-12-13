"""voice-hormones: Gesprächslage als Zustand aus Hormonwerten für LiveKit-Voice-Agents.

Ein Kern für alle Agenten, ein Adapter je Modell, ein Profil je Agent. Anleitung: README.md.
"""

from .adapters import (
    AutoAdapter,
    CallbackAdapter,
    ChatContextAdapter,
    GPTLiveAdapter,
    HintAdapter,
    InstructionsAdapter,
    TurnAdapter,
    gemini_adapter,
)
from .engine import HormoneState, Step, advance
from .profile import HormoneProfile, ProfileError, builtin_names
from .prompt import backend_section, guide_tables, voice_section
from .switch import enabled, env_enabled

try:  # LiveKit-Teile; ohne livekit-agents (z. B. in Hermes) fehlen nur diese
    from .controller import HormoneController
    from .kit import HormoneKit, adapter_for, install, is_duplex
except ImportError:  # pragma: no cover - nur ohne livekit-agents
    pass

__version__ = "0.3.0"

__all__ = [
    "AutoAdapter",
    "CallbackAdapter",
    "ChatContextAdapter",
    "GPTLiveAdapter",
    "HintAdapter",
    "HormoneController",
    "HormoneKit",
    "HormoneProfile",
    "HormoneState",
    "InstructionsAdapter",
    "ProfileError",
    "Step",
    "TurnAdapter",
    "adapter_for",
    "advance",
    "backend_section",
    "builtin_names",
    "enabled",
    "env_enabled",
    "gemini_adapter",
    "guide_tables",
    "install",
    "is_duplex",
    "voice_section",
]
