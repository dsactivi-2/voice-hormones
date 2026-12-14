"""Hermes-Plugin voice-hormones-lage: gibt einem Hermes-Agenten eine Gesprächslage.

Der Code liegt im Paket voice_hormones (Modul ``voice_hormones.hermes``). Hermes verwaltet keine
Abhängigkeiten aus Git, und ``hermes plugins install`` legt nur eine Kopie dieses Ordners an.
Deshalb liefert das Plugin das Paket unter ``_vendor/`` mit (Issue #11).

Reihenfolge beim Laden des Pakets:
1. ``VOICE_HORMONES_SRC`` (Ordner, der ``voice_hormones`` enthält), wenn gesetzt
2. mitgelieferte Kopie ``_vendor/``
3. schon installiertes Paket
4. Klon des Repos, wenn das Plugin per Symlink darin liegt (``<repo>/src``)

Einstellungen (nur diese drei Schlüssel werden gelesen):
``VOICE_HORMONES_ENABLED`` (``true`` schaltet ein), ``VOICE_HORMONES_PROFILE`` (eingebautes Profil
wie ``recruiting_bs`` oder Pfad zu einer TOML-Datei), ``VOICE_HORMONES_SRC``.
Quelle: zuerst die ``.env`` des Hermes-Profils, in dessen ``plugins/``-Ordner das Plugin liegt
(``<profil>/plugins/voice-hormones-lage`` → ``<profil>/.env``), sonst die Umgebung des Prozesses.
Hermes lädt die ``.env`` eines Profils im Gateway-Betrieb nicht in die Umgebung des Prozesses;
deshalb liest das Plugin sie selbst. Ohne ``VOICE_HORMONES_ENABLED=true`` meldet es weder Tool
noch Hook an.
"""

import logging
import os
import sys
from pathlib import Path

logger = logging.getLogger("voice_hormones")

HERE = Path(__file__).resolve().parent
KEYS = ("VOICE_HORMONES_ENABLED", "VOICE_HORMONES_PROFILE", "VOICE_HORMONES_SRC")


def _read_env_file(path):
    """Liest nur die drei Schlüssel aus einer .env-Datei. Wirft nie."""
    values = {}
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except OSError:
        return values
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[len("export ") :].lstrip()
        key, _, value = line.partition("=")
        key = key.strip()
        if key not in KEYS:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        elif " #" in value:
            value = value.split(" #", 1)[0].rstrip()
        values[key] = value
    return values


def _profile_env_file(plugin_dir=HERE):
    """``<profil>/.env``, wenn das Plugin unter ``<profil>/plugins/`` liegt, sonst None."""
    if plugin_dir.parent.name == "plugins":
        return plugin_dir.parent.parent / ".env"
    return None


def settings(plugin_dir=HERE, environ=None):
    """Einstellungen: Profil-.env vor Umgebung des Prozesses. Gibt (Werte, Quelle) zurück."""
    environ = os.environ if environ is None else environ
    values = {k: environ[k] for k in KEYS if environ.get(k)}
    source = "Umgebung" if values else "keine"
    env_file = _profile_env_file(plugin_dir)
    if env_file is not None:
        from_file = {k: v for k, v in _read_env_file(env_file).items() if v}
        if from_file:
            values.update(from_file)
            source = f"{env_file}"
    return values, source


def _candidates(values):
    src = values.get("VOICE_HORMONES_SRC")
    if src:
        yield Path(src).expanduser()
    yield HERE / "_vendor"
    yield None  # schon installiertes Paket
    repo_src = HERE.parents[2] / "src" if len(HERE.parents) > 2 else None
    if repo_src is not None:
        yield repo_src


def _load(values):
    for path in _candidates(values):
        if path is not None:
            if not (path / "voice_hormones" / "hermes.py").is_file():
                continue
            if str(path) not in sys.path:
                sys.path.insert(0, str(path))
        try:
            from voice_hormones import hermes
        except ImportError:
            continue
        return hermes
    raise ImportError("voice_hormones")


def register(ctx):
    values, source = settings()
    try:
        hermes = _load(values)
    except ImportError:
        logger.warning(
            "voice-hormones-lage: Paket voice_hormones nicht gefunden, Plugin bleibt aus"
        )
        return
    from voice_hormones.switch import env_enabled

    enabled = env_enabled(values.get("VOICE_HORMONES_ENABLED"))
    logger.info(
        "voice-hormones-lage: Einstellungen aus %s, an=%s, Profil=%s",
        source,
        enabled,
        values.get("VOICE_HORMONES_PROFILE") or "-",
    )
    hermes.register(ctx, values.get("VOICE_HORMONES_PROFILE") or None, enabled=enabled)
