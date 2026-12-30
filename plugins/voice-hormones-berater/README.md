# voice-hormones-berater

Ein Plugin für Coding-Agenten (Claude Desktop, Claude Code, Codex, Hermes), das ein Hormon-Profil für [voice-hormones](https://github.com/dsactivi-2/voice-hormones) vom ersten Gedanken bis zum Einbau begleitet: beraten, dosieren, eintragen, Hinweise schreiben, einbauen.

Stand: Version 0.5.2, passend zum Paket voice-hormones v0.3.1. Text für Coding-Agenten; einziger Code ist der Hermes-Einstieg, der die Skills anmeldet.

## Wofür

voice-hormones gibt einem Voice- oder Chat-Agenten eine Gesprächslage: Das Modell meldet, was gerade passiert (Zeitdruck, Einwand, Ärger …), das Paket rechnet daraus fünf Werte und schickt der Agentin bei einem Wechsel einen Hinweis, wie sie ab jetzt spricht.

Die Frage, die dieses Plugin beantwortet: **Welche Lagen und welche Werte braucht mein Agent, und warum?**

## Inhalt

| Baustein | Art | Wofür |
|---|---|---|
| `hormon-berater` | Agent | Beratungsgespräch mit konkreten Werten und Begründung |
| `hormon-berater-anleitung` | Skill | Ablauf: was kommt wann, welcher Skill ist zuständig |
| `voice-hormones-dosierung` | Skill | Lagen und Hormone wählen, auf null setzen, Grundwerte, Deltas, Schwellen, Symptom → Änderung |
| `voice-hormones-profil` | Skill | Profil-Datei anlegen, ändern, prüfen, simulieren |
| `voice-hormones-anweisungen` | Skill | Lage-Hinweise und Prompt-Abschnitte |
| `voice-hormones-einbau` | Skill | Einbau in LiveKit-Agenten |
| `voice-hormones-hermes` | Skill | Gesprächslage in Hermes-Agenten |

Dazu zwei Nachschlagedateien im Dosierungs-Skill: der Katalog aller sechs eingebauten Profile (erzeugt aus dem Paket) und die Kurzfassung der arXiv-Recherche mit 31 Arbeiten.

## Die Grundsätze

- **Fünf Hormone:** `cortisol`, `dopamin`, `oxytocin`, `adrenalin`, `gaba`. Alle fünf stehen in jedem Profil. Was ein Einsatzfall nicht braucht, wird auf null gesetzt, nie gelöscht.
- **Lagen zuerst:** Die Lagen sind je Rolle verschieden. Der Berater passt einen Einsatzfall zuerst über die Lagen an, dann über die Hormone.
- **Erst eingrenzen, dann drehen:** Klingt der Agent falsch, wird geklärt, ob es am Erkennen, Rechnen, Zustellen oder Wirken liegt. Nur ein Rechenfehler ist ein Fall für Werte.
- **Nachgerechnet:** Jede Zahl im Dosierungs-Skill ist mit der Engine des Pakets geprüft.
- **Entwurf bis zur Freigabe:** Der Berater schlägt vor. Geschrieben und eingeschaltet wird erst nach „bestätige“ des Owners.

## Schnellstart

**Claude Desktop:** `bash scripts/pakete.sh`, dann `dist/voice-hormones-berater.plugin` auf der Seite „Plugins“ über „Add“ → „Upload plugin“ hochladen. Danach das Plugin `voice-hormones` und einzeln gespeicherte voice-hormones-Skills abschalten, sonst sind sie doppelt.

**Claude Code:** `/plugin install voice-hormones-berater --marketplace dsactivi-2/voice-hormones-berater`, oder ohne Installation `claude --plugin-dir <Pfad zu diesem Repo>`

**Hermes:** `hermes -p <profil> plugins install dsactivi-2/voice-hormones-berater --enable`, dann `hermes -p <profil> tools enable --platform cli skills`.

Alle Wege mit Einzelheiten: [docs/INSTALLATION.md](docs/INSTALLATION.md).

Dann zum Beispiel:

> Berate mich: welche Lagen und Hormone braucht mein Support-Bot im Chat?

> Adrenalin brauche ich für diesen Agenten nicht, setz es auf null.

> Mein Telesales-Agent wirkt pushy, was ändere ich?

Mehr Beispiele und der ganze Weg: [docs/BENUTZUNG.md](docs/BENUTZUNG.md).

## Dokumentation

| | |
|---|---|
| [docs/BENUTZUNG.md](docs/BENUTZUNG.md) | Anleitung für Menschen |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Installieren, alte Einträge abschalten |
| [docs/ARCHITEKTUR.md](docs/ARCHITEKTUR.md) | Wie das Paket rechnet, wie die Bausteine zusammenspielen |
| [docs/ENTSCHEIDUNGEN.md](docs/ENTSCHEIDUNGEN.md) | Was entschieden ist und warum |
| [docs/ABHAENGIGKEITEN.md](docs/ABHAENGIGKEITEN.md) | Was Plugin, Skills und Ziel-Agent brauchen |
| [docs/PRUEFSTAND.md](docs/PRUEFSTAND.md) | Was geprüft ist und was nicht |
| [docs/ENTWICKLUNG.md](docs/ENTWICKLUNG.md) | Prüfen, bauen, Paket-Version übernehmen |
| [docs/forschung/](docs/forschung/) | Originale der arXiv-Recherche |
| [AGENTS.md](AGENTS.md) | Regeln für Coding-Agenten in diesem Repo |
| [CHANGELOG.md](CHANGELOG.md) | Versionen |

## Was nicht geprüft ist

Installation in Claude Desktop, Hermes und Codex; Zustellung der Hinweise mit LiveKit; Wirkung im echten Gespräch. Einzelheiten in [docs/PRUEFSTAND.md](docs/PRUEFSTAND.md).

## Herkunft

Die Skills `-profil`, `-anweisungen`, `-einbau` und `-hermes` stammen aus dem Paket-Repo (`plugins/voice-hormones/skills`, Commit 3f9d3ba) und sind hier um Verweise auf die Dosierung ergänzt. Ändert sich das Paket, werden sie nachgezogen.

## Hilfsmittel außerhalb des Repos

- Hormon-Regler: [`docs/hormon-regler/index.html`](docs/hormon-regler/index.html) im Browser öffnen, Artefakt: https://claude.ai/artifact/9FJ9NegKyQT6DDYyMzfj5r (Forschungsmodell mit zehn Hormonen, nicht das Paket)
- Sheet „Hormon-Katalog voice-hormones“: https://claude.ai/artifact/6CeGqFzxWbSTDdv1NoKnMT

Keine MCP-Server, keine Umgebungsvariablen, keine Secrets.
