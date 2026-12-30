# Plugin und Skills für Coding-Agenten

Dieses Plugin ist für Coding-Agenten (Claude Code, Claude Desktop, Codex, Hermes) gedacht, die voice-hormones in andere Agenten einbauen. Den Voice-Agenten selbst braucht man dafür nicht.

Nicht verwechseln: Soll ein **Hermes-Agent selbst** eine Gesprächslage bekommen, ist das das Hermes-Plugin `integrations/hermes/voice-hormones-lage/` (`docs/EINBAU.md`, Abschnitt „Hermes-Agent“).

Stand: 2026-12-13. Formate in der Doku der Anbieter nachgelesen, Quellen am Ende.

## Aufbau

Ein Plugin-Ordner für alle: `plugins/voice-hormones/`.

| Datei | Für |
| --- | --- |
| `skills/<skill>/SKILL.md` | alle; die vier Skills liegen nur hier |
| `.claude-plugin/plugin.json` | Claude Code, claude.ai, Claude Desktop |
| `plugin.json` | Codex und Hermes; Format Agent Plugins 1.0.0, OpenAI-Angaben unter `extensions.com.openai` |

Marktplätze im Repo-Wurzelordner:

| Datei | Für |
| --- | --- |
| `.claude-plugin/marketplace.json` | Claude Code, Marktplatz `activi-voice-hormones` |
| `.agents/plugins/marketplace.json` | Codex, Marktplatz `activi-voice-hormones` |

| Skill | Wofür |
| --- | --- |
| `voice-hormones-einbau` | Paket in einen LiveKit-Voice- oder Chat-Agenten einbauen: Modell und Adapter, Schalter, Prompts, Tools, Tags, Tests, Deploy-Weg |
| `voice-hormones-profil` | Profil einrichten und konfigurieren: Rolle, Lagen, Werte, Charakter über Grundwerte, Sprache, `pruefen`, `simulieren`, Szenarien |
| `voice-hormones-anweisungen` | Anweisungen schreiben: Lage-Hinweise, Beschreibung der Lagen, Prompt-Abschnitte, Grundprompt prüfen, Abschnitt für `AGENTS.md`/`CLAUDE.md` im Agenten-Repo |
| `voice-hormones-hermes` | Hermes-Agenten eine Gesprächslage geben und sie an eine gewünschte Persönlichkeit anpassen (Support, Sales, Kundensupport …): Logik, Wunsch → Änderung, Chat statt Telefon, Einbau des Hermes-Plugins. Ausführlicher Guide: `skills/voice-hormones-hermes/references/guide.md` |

Das Repo ist privat. Jeder Weg unten braucht auf dem Rechner Zugriff auf GitHub (angemeldetes `gh`, Git-Zugangsdaten oder SSH-Schlüssel).

## Claude Code

```bash
claude plugin marketplace add dsactivi-2/voice-hormones
claude plugin install voice-hormones@activi-voice-hormones
```

Aktualisieren:

```bash
claude plugin marketplace update activi-voice-hormones
claude plugin update voice-hormones@activi-voice-hormones
```

Die Skills heißen dann `/voice-hormones:voice-hormones-einbau` usw.

## claude.ai und Claude Desktop

```bash
bash scripts/skill-pakete.sh
```

Das Skript legt `dist/voice-hormones.plugin` an, dazu je Skill `dist/<skill>.skill`. Das Plugin oder die einzelnen Skills unter Einstellungen hochladen, soweit die Organisation das erlaubt. Updates kommen hier nicht von selbst; nach einer neuen Version erneut hochladen.

## Codex

Laut OpenAI-Doku legt man den Marktplatz mit der Codex-CLI an und installiert das Plugin in der ChatGPT-Desktop-App:

```bash
codex plugin marketplace add dsactivi-2/voice-hormones
```

Danach die ChatGPT-Desktop-App neu starten; das Plugin erscheint im Plugin-Verzeichnis unter dem Marktplatz „activi voice-hormones“.

Ohne Plugin geht es auch: die vier Skill-Ordner in `.agents/skills/` des Agenten-Repos kopieren.

## Hermes Agent (Nous Research)

Hermes lädt Plugins im Format Agent Plugins 1.0.0 und liest deren `skills/*/SKILL.md`. Installation des Unterordners aus dem Repo:

```bash
hermes plugins install dsactivi-2/voice-hormones/plugins/voice-hormones --no-enable
hermes plugins enable voice-hormones
```

Prüfen:

```bash
hermes plugins validate ~/voice-hormones/plugins/voice-hormones
```

Die Skills heißen in Hermes `voice-hormones:voice-hormones-einbau` usw. Laut Hermes-Doku stehen Skills aus Plugins nicht im Skill-Index und nicht in `hermes skills list`; das Modell lädt sie nur ausdrücklich mit `skill_view("voice-hormones:<skill>")`. Dafür muss im Profil der Toolset `skills` an sein (`hermes -p <profil> tools enable --platform cli skills`, je Plattform). Im Auftrag den Skill deshalb mit Namen nennen. Für ein privates Repo nimmt Hermes `GITHUB_TOKEN` oder `GH_TOKEN`, sonst die Anmeldung von `gh`, sonst die Git-Zugangsdaten.

Ohne Plugin geht es auch: in `~/.hermes/config.yaml` unter `skills.external_dirs` den Ordner `~/voice-hormones/plugins/voice-hormones/skills` eintragen.

## Noch nicht getestet

- Codex: Anzeige in der ChatGPT- bzw. Codex-Desktop-App. Geprüft ist am 2026-12-13 die Installation mit Codex CLI 0.177.4: `voice-hormones` 0.2.0 aus dem Marktplatz `activi-voice-hormones` installiert und aktiviert, alle drei Skills geladen.
- Hermes: `hermes plugins install` mit Unterordner aus dem privaten Repo und `hermes plugins validate`.
- `category` ist `Productivity`, der einzige Wert, den die Codex-Doku als Beispiel nennt; eine vollständige Liste gibt sie nicht an.

Geprüft ist `claude plugin validate .` (bestanden) und `tests/test_skills.py` (Format, Namen, Versionen, Pfade beider Marktplätze).

## Pflege

- Skills nur unter `plugins/voice-hormones/skills/` ändern.
- Version gleich halten in `pyproject.toml`, `plugins/voice-hormones/plugin.json` und `plugins/voice-hormones/.claude-plugin/plugin.json`; der Test prüft das.

## Quellen

Gelesen am 2026-12-13:

- Claude Code, Marktplatz anlegen: <https://code.claude.com/docs/en/plugin-marketplaces>
- Codex, Plugins bauen (Manifest, Marktplatz, `policy`, Quellen): <https://developers.openai.com/codex/plugins/build>
- Hermes, Plugins (Installation, Unterordner, privates Repo, Aktivieren): <https://hermesagent.com/docs/user-guide/features/plugins>
- Hermes, Plugin-Entwicklung (Agent Plugins 1.0.0, `validate`, `doctor`): <https://hermesagent.com/docs/developer-guide/plugins>
- Hermes, Skills (`external_dirs`): <https://hermesagent.com/docs/user-guide/features/skills>

Gemeinsamer Entwicklungsmarktplatz für voice-hormones 0.3.1 und voice-hormones-berater 0.5.3. Im lokalen Checkout installieren: `codex plugin marketplace add .`, dann `codex plugin add voice-hormones-berater@activi-voice-hormones`.
