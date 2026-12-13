# Plugin voice-hormones

Ein Plugin-Ordner für Claude, Codex und Hermes. Die vier Skills liegen nur einmal unter `skills/`; die Manifeste verweisen darauf.

| Datei | Für |
| --- | --- |
| `skills/voice-hormones-einbau/` | Einbau in einen Voice- oder Chat-Agenten |
| `skills/voice-hormones-profil/` | Profil einrichten und konfigurieren |
| `skills/voice-hormones-anweisungen/` | Hinweise, Lagen und Prompts schreiben |
| `skills/voice-hormones-hermes/` | Einbau in Hermes-Agenten und Anpassen an eine gewünschte Persönlichkeit; ausführlicher Guide in `references/guide.md` |
| `.claude-plugin/plugin.json` | Claude Code, claude.ai, Claude Desktop |
| `plugin.json` | Codex und Hermes (Format Agent Plugins 1.0.0) |

Installation je Agent: `docs/SKILLS.md` im Repo `dsactivi-2/voice-hormones`.

Bei einer neuen Version die Version gleich halten in `plugin.json`, `.claude-plugin/plugin.json` und `pyproject.toml` (Test `tests/test_skills.py`).
