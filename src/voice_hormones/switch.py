"""Schalter: Ist das Modul für dieses Gespräch an?"""

from __future__ import annotations


def enabled(value: object, name: str = "hormones_enabled") -> tuple[bool, tuple[str, ...]]:
    """Nur der Boolean ``true`` schaltet ein; fehlt der Wert oder ist er ungültig: aus.

    Gibt zusätzlich Warnungen zurück, die der Agent loggen kann. Gedacht für einen Wert aus
    Dispatch-Metadaten (JSON) oder der Antwort eines Webhooks.
    """
    if value is None or value is False:
        return False, ()
    if value is True:
        return True, ()
    return False, (f"{name} ist kein Boolean – Hormon-Modul bleibt aus",)


def env_enabled(value: str | None) -> bool:
    """Für Umgebungsvariablen: ``true``, ``1``, ``yes`` (Groß- und Kleinschreibung egal)."""
    return (value or "").strip().lower() in {"true", "1", "yes"}
