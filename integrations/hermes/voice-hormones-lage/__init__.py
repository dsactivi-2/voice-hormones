"""Hermes-Plugin voice-hormones-lage: gibt einem Hermes-Agenten eine Gesprächslage.

Der Code liegt im Paket voice_hormones (Modul ``voice_hormones.hermes``). Hermes verwaltet keine
Abhängigkeiten aus Git; das Plugin lädt das Paket deshalb aus dem Klon des Repos, in dem es
liegt (``<repo>/src``), oder aus ``VOICE_HORMONES_SRC``. Ist das Paket schon installiert, wird
dieses genommen.

Einschalten und Profil: Umgebungsvariablen ``VOICE_HORMONES_ENABLED=true`` und
``VOICE_HORMONES_PROFILE`` (eingebautes Profil wie ``recruiting_bs`` oder Pfad zu einer TOML-Datei).
Ohne ``VOICE_HORMONES_ENABLED=true`` meldet das Plugin weder Tool noch Hook an.
"""

import logging
import os
import sys
from pathlib import Path

logger = logging.getLogger("voice_hormones")


def _load():
    try:
        from voice_hormones import hermes
    except ImportError:
        src = os.getenv("VOICE_HORMONES_SRC") or str(Path(__file__).resolve().parents[3] / "src")
        if src not in sys.path:
            sys.path.insert(0, src)
        from voice_hormones import hermes
    return hermes


def register(ctx):
    try:
        hermes = _load()
    except ImportError:
        logger.warning("voice-hormones-lage: Paket voice_hormones nicht gefunden, Plugin bleibt aus")
        return
    hermes.register(ctx)
