# AGENTS.md – voice-hormones-berater

Vertrag für alle Coding-Agents (Claude Code, Codex, Hermes …) und Menschen, die in diesem Repo arbeiten.

## Worum es geht

Ein Plugin für Coding-Agenten, das beim Hormon-Profil für [voice-hormones](https://github.com/dsactivi-2/voice-hormones) berät und es bis zum Einbau begleitet. Es enthält Text: einen Agenten, sechs Skills, zwei Nachschlagedateien. Einziger Code zur Laufzeit ist `__init__.py`, das in Hermes die Skills anmeldet. Owner: Denis.

Wer das Plugin **benutzen** will: [`README.md`](README.md) und [`docs/BENUTZUNG.md`](docs/BENUTZUNG.md). Dieses Dokument regelt die Arbeit **an** diesem Repo.

## Aufbau

```
.claude-plugin/plugin.json   Manifest für Claude Desktop, claude.ai, Claude Code
.claude-plugin/marketplace.json  Marktplatz-Eintrag für Claude Code
plugin.json                  Manifest für Codex (Agent Plugins 1.0.0)
plugin.yaml, __init__.py     Einstieg für Hermes: meldet die Skills an
agents/hormon-berater.md     Berater-Agent (nur Claude)
skills/
  hormon-berater-anleitung/  Ablauf und Zuständigkeiten
  voice-hormones-dosierung/  Lagen und Hormone wählen, auf null setzen, Werte, Symptome
    references/katalog.md    erzeugt aus dem Paket, nicht von Hand ändern
    references/forschung.md  Kurzfassung der arXiv-Recherche
  voice-hormones-profil/     Profil-Datei anlegen, prüfen, simulieren      (aus dem Paket-Repo)
  voice-hormones-anweisungen/ Hinweise und Prompt-Abschnitte               (aus dem Paket-Repo)
  voice-hormones-einbau/     Einbau in LiveKit-Agenten                     (aus dem Paket-Repo)
  voice-hormones-hermes/     Einbau in Hermes-Agenten, mit references/guide.md (aus dem Paket-Repo)
scripts/pakete.sh            prüft und baut dist/*.plugin und dist/*.skill
scripts/katalog.py           erzeugt references/katalog.md aus einem Klon des Pakets
tests/check.py               Manifeste, Versionen, Frontmatter, Verweise
tests/paket.py               Abgleich mit einem Klon des Pakets: Stand, Skills, Katalog, Rezepte
.github/workflows/pruefen.yml  Prüfungen für Pull Requests und main: beide Tests, Paketbau, gitleaks
docs/                        Architektur, Benutzung, Installation, Abhängigkeiten, Entwicklung, Entscheidungen, Prüfstand
docs/forschung/              Originale der arXiv-Recherche vom 14.12.2026
docs/hormon-regler/          Hormon-Regler als eigenständige HTML-Seite (Forschungsmodell, Kopie des Artefakts)
```

## Regeln

- **Das Paket ist maßgeblich.** Jede Zahl, jeder Befehl und jeder Name in den Skills muss zu `dsactivi-2/voice-hormones` passen. Stand hier: Paket v0.3.1, Commit 3f9d3ba.
- **Nichts behaupten, was nicht nachgerechnet ist.** Wer in `voice-hormones-dosierung` eine Zahl, eine Schwelle oder ein Rezept ändert, rechnet es mit `python -m voice_hormones simulieren` nach, trägt den Fall in `tests/paket.py` ein und nennt das Ergebnis im PR. Eine Schwelle, die genau auf dem erreichten Wert liegt, ändert nichts.
- **Fünf Hormone.** `cortisol`, `dopamin`, `oxytocin`, `adrenalin`, `gaba`. Alle fünf stehen in jedem Profil; nicht benötigte werden auf null gesetzt (Grundwert 0,00 und aus den Deltas aller Lagen), nie gelöscht. Ein weiteres Hormon ist eine Entscheidung des Owners.
- **Die vier Skills aus dem Paket-Repo** (`-profil`, `-anweisungen`, `-einbau`, `-hermes`) werden dort gepflegt. Hier nur Verweise auf die Dosierung ergänzen. Inhaltliche Änderungen gehören ins Paket-Repo und werden danach hierher übernommen.
- **`references/katalog.md` nie von Hand ändern.** Neu erzeugen mit `scripts/katalog.py`.
- **Profile sind Prompting.** Das Plugin schlägt vor und kennzeichnet als Entwurf; über Profile entscheidet der Owner des jeweiligen Agenten.
- **Belegt, abgeleitet, offen trennen.** Mechanik stammt aus dem Paket, Wirkrichtungen aus der Recherche, Erfahrungsregeln sind als solche benannt. Was nur in Hermes oder nur im Gespräch prüfbar wäre und nicht geprüft ist, steht in [`docs/PRUEFSTAND.md`](docs/PRUEFSTAND.md).
- Keine Secrets, keine echten Personendaten, keine echten Transkripte im Repo.
- Sprache: Doku und Skills Deutsch; Bezeichner wie im Paket.

## Arbeitsweise

- `main` nur per PR. Branch `<type>/<kurz>`, Conventional Commits. Ein PR wird erst gemergt, wenn die Prüfungen grün sind.
- Versionen nach SemVer. Die Nummer steht gleich in `.claude-plugin/plugin.json`, `plugin.json` und `plugin.yaml`, dazu ein Abschnitt in `CHANGELOG.md` und die Stand-Zeile im `README.md`; `tests/check.py` prüft Manifeste und Changelog.
- Doku im selben PR: Skill oder Agent geändert → `README.md`, `docs/ARCHITEKTUR.md`, `docs/BENUTZUNG.md`. Neue Paket-Version übernommen → `scripts/katalog.py` laufen lassen, Stand in `README.md`, `AGENTS.md` und `docs/PRUEFSTAND.md` nachziehen.
- Ohne Freigabe des Owners nie: Release-Tag, Force-Push, Löschen, Sichtbarkeit des Repos ändern.

## Befehle

| Zweck | Befehl |
| --- | --- |
| Prüfen | `python3 tests/check.py` |
| Mit dem Paket abgleichen | `python3 tests/paket.py <Klon von voice-hormones>` |
| Pakete bauen | `bash scripts/pakete.sh` |
| Katalog neu erzeugen | `python3 scripts/katalog.py <Klon von voice-hormones> > skills/voice-hormones-dosierung/references/katalog.md` |
| Rezept nachrechnen (im Klon des Pakets) | `PYTHONPATH=src python3 -m voice_hormones simulieren <profil oder datei> <lage[:stärke]> …` |

Die Skripte dieses Repos brauchen Python ab 3.11 und sonst nichts. Was die Skills und der Ziel-Agent brauchen, steht in [`docs/ABHAENGIGKEITEN.md`](docs/ABHAENGIGKEITEN.md).
