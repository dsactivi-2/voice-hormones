# Skills und Plugins für Coding-Agenten

Diese Skills sind für Coding-Agenten (Claude Code, Codex, Hermes) gedacht, die voice-hormones in andere Agenten einbauen. Den Voice-Agenten selbst braucht man dafür nicht.

Stand: 2026-12-13. Die Formate sind in der Doku der Anbieter nachgelesen, Quellen am Ende.

## Die Skills

| Skill | Wofür |
| --- | --- |
| `voice-hormones-einbau` | Paket in einen LiveKit-Voice- oder Chat-Agenten einbauen: Modell und Adapter, Schalter, Prompts, Tools, Tags, Tests, Deploy-Weg |
| `voice-hormones-profil` | Profil einrichten und konfigurieren: Rolle, Lagen, Werte, Charakter über Grundwerte, Sprache, `pruefen`, `simulieren`, Szenarien |
| `voice-hormones-anweisungen` | Anweisungen schreiben: Lage-Hinweise, Beschreibung der Lagen, Prompt-Abschnitte, Grundprompt prüfen, Abschnitt für `AGENTS.md`/`CLAUDE.md` im Agenten-Repo |

Alle drei liegen unter `skills/` im Format `SKILL.md` nach dem offenen Standard [agentskills.io](https://agentskills.io). Claude Code, Codex und Hermes lesen dieses Format ohne Umwandlung. Es gibt deshalb nur **eine** Quelle; die Pakete unten zeigen alle auf diesen Ordner.

## Claude Code (Plugin)

Das Repo ist zugleich ein Plugin-Marktplatz (`.claude-plugin/marketplace.json`) mit dem Plugin `voice-hormones` im Wurzelordner (`.claude-plugin/plugin.json`).

```bash
claude plugin marketplace add dsactivi-2/voice-hormones
claude plugin install voice-hormones@activi-voice-hormones
```

Das Repo ist privat. Claude Code holt es mit den Git-Zugangsdaten des Rechners; wer `git clone https://github.com/dsactivi-2/voice-hormones` ausführen kann, kann auch den Marktplatz hinzufügen. Die Skills heißen dann `/voice-hormones:voice-hormones-einbau` usw.

Prüfen vor dem Veröffentlichen einer Änderung:

```bash
claude plugin validate .
```

## claude.ai und Claude Desktop (Upload)

```bash
bash scripts/skill-pakete.sh
```

Das Skript legt je Skill eine Datei `dist/<skill>.skill` an (ZIP mit dem Skill-Ordner). Hochladen unter Einstellungen → Skills, je nach Organisation nur erlaubt, wenn der Admin Uploads freigegeben hat.

## Codex

Codex liest Skills aus `.agents/skills/` im Repository (vom Arbeitsordner bis zur Repo-Wurzel). Im Repo des Agenten, der voice-hormones bekommt:

```bash
mkdir -p .agents/skills
cp -R /Pfad/zu/voice-hormones/skills/voice-hormones-* .agents/skills/
```

Danach Codex neu starten. Im Gespräch mit `$voice-hormones-einbau` aufrufen oder einfach die Aufgabe beschreiben.

Als Plugin: `.codex-plugin/plugin.json` beschreibt dieselben Skills für das Plugin-Format von Codex. Laut OpenAI-Doku wird ein Plugin über einen Marktplatz-Eintrag verteilt und in der ChatGPT-Desktop-App installiert und getestet. Dieser Weg ist **noch nicht getestet**; bis dahin ist die Kopie nach `.agents/skills/` der verlässliche Weg.

## Hermes Agent (Nous Research)

Hermes liest Skills aus `~/.hermes/skills/` und aus zusätzlichen Ordnern. Für ein privates Repo ist der einfachste Weg ein lokaler Klon als zusätzlicher Ordner in `~/.hermes/config.yaml`:

```yaml
skills:
  external_dirs:
    - ~/voice-hormones/skills
```

Mit `git pull` im Klon sind die Skills aktuell. Alternativ die Ordner nach `~/.hermes/skills/` kopieren. Ob `hermes skills install dsactivi-2/voice-hormones/skills/voice-hormones-einbau` mit dem privaten Repo funktioniert, ist **nicht getestet**.

## Pflege

- Skills nur unter `skills/` ändern, nie in einer Kopie.
- Version in `.claude-plugin/plugin.json` und `.codex-plugin/plugin.json` mit der Paket-Version mitziehen.
- `tests/test_skills.py` prüft ohne Netz: jeder Skill hat `name` und `description`, der Name passt zum Ordner, die Manifeste sind gültig.

## Quellen

Gelesen am 2026-12-13:

- Claude Code, Marktplatz anlegen: <https://code.claude.com/docs/en/plugin-marketplaces>
- Codex, Skills: <https://developers.openai.com/codex/skills> und Plugins bauen: <https://developers.openai.com/codex/plugins/build>
- Hermes Agent, Skills: <https://hermesagent.com/docs/user-guide/features/skills>
