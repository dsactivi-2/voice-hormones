# Abhängigkeiten

Stand 2026-12-20, geprüft gegen voice-hormones 0.3.1 (Commit 3f9d3ba).

## Das Plugin selbst

| Braucht | Wofür | Stand |
|---|---|---|
| nichts zur Laufzeit | Agent und Skills sind Text | erfüllt |
| Python ab 3.11 | `tests/check.py`, `tests/paket.py`, `scripts/katalog.py` (nutzen `tomllib`) | geprüft mit 3.11 und 3.13 |
| `bash`, `zip` | `scripts/pakete.sh` | geprüft |
| `git` und ein Klon von voice-hormones | `scripts/katalog.py`, `tests/paket.py` | geprüft |

Keine MCP-Server, keine Umgebungsvariablen, keine Secrets, keine Python-Pakete.

## Was die Skills beim Arbeiten voraussetzen

| Voraussetzung | Wer sie braucht | Stand |
|---|---|---|
| Klon von `dsactivi-2/voice-hormones` | `-profil`, `-dosierung`, `-hermes` für `pruefen`, `simulieren`, `tabellen` | Repo derzeit öffentlich lesbar; wird es privat, braucht der Agent GitHub-Zugang |
| `uv` | die Befehle in `-profil` und `-einbau` stehen als `uv run …` | ohne `uv` im Klon: `PYTHONPATH=src python3 -m voice_hormones …` (so in `-hermes` und in diesem Repo geprüft) |
| Python 3.12 oder 3.13 | Paket installieren (`requires-python >=3.12,<3.14`) | geprüft mit 3.13 |
| Python 3.11 für die Kommandozeile ohne Installation | `-hermes` nennt 3.11 | mit 3.11.15 ausgeführt: `pruefen` und `simulieren` laufen |
| Tag `v0.3.1` im Paket-Repo | `-einbau` (`uv add …@v0.3.1`), `-hermes` | Tag vorhanden |
| alle genannten Dateien im Paket-Repo (`docs/PROFIL.md`, `docs/EINBAU.md`, `benchmark/szenarien/`, `integrations/hermes/voice-hormones-lage/` …) | alle Skills | 18 Pfade geprüft, alle vorhanden |

## Was der Ziel-Agent braucht

Das ist nicht Teil des Plugins, aber Folge des Einbaus.

| Ziel | Braucht | Quelle |
|---|---|---|
| LiveKit-Agent | `livekit-agents >=1.8.13,<2`, Python 3.12 oder 3.13, Paket `voice-hormones` in fester Version; für LiveKit Cloud das Wheel unter `vendor/` | `pyproject.toml` des Pakets, Skill `-einbau` |
| Hermes-Agent | Hermes-Plugin `voice-hormones-lage` ab v0.3.1, in der `.env` des Hermes-Profils `VOICE_HORMONES_ENABLED` und `VOICE_HORMONES_PROFILE` (wahlweise `VOICE_HORMONES_SRC`) | Skill `-hermes`, Guide Abschnitt 3 |
| Coding-Agent in Hermes | Hermes mit Plugin-Unterstützung (getestet 0.19.0), Toolset `skills` eingeschaltet, sonst lädt `skill_view` nichts | `docs/INSTALLATION.md` |

Die drei Umgebungsvariablen, die die Skills nennen, sind genau die, die der Paket-Code liest. `stepsales-agent-lab` nutzt `livekit-agents ~=1.9.6` und liegt damit im erlaubten Bereich.

## Abhängigkeiten nach außen

| Was | Folge |
|---|---|
| Die vier Skills aus dem Paket-Repo sind eine Kopie | Bei einer neuen Paket-Version von Hand nachziehen (`docs/ENTWICKLUNG.md`). `tests/paket.py` meldet, wenn der Paket-Stand ein anderer ist oder eine Zeile aus dem Paket hier fehlt. |
| `references/katalog.md` hängt am Paket-Stand | Nach jeder Paket-Version neu erzeugen; `tests/paket.py` meldet einen veralteten Katalog |
| Artefakt „Hormon-Regler“ und Sheet „Hormon-Katalog“ | Liegen im Claude-Konto des Owners. Andere Leser dieses öffentlichen Repos können die Links nicht öffnen. Das Plugin funktioniert ohne sie. |
| Nachprüfung der Recherche (Verifikation, Vertiefung) | Liegt nicht im Repo. `references/forschung.md` fasst sie zusammen. |

## Offen

- Die Prüfungen auf GitHub holen das Paket ohne Anmeldung; das geht nur, solange `dsactivi-2/voice-hormones` öffentlich lesbar ist.
- Das Plugin hat kein Icon (Hinweis von `claude plugin validate`).
- Installation in Claude Desktop und Codex nicht getestet (`docs/PRUEFSTAND.md`).
