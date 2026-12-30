# Changelog

## [Unreleased]

### Added
- `.github/workflows/pruefen.yml`: Prüfungen für jeden Pull Request und jeden Stand auf `main` – `tests/check.py`, `tests/paket.py` gegen das Paket v0.3.1 (Python 3.11 und 3.13), Paketbau, gitleaks über die ganze Historie.
- `.github/dependabot.yml`: monatliche Updates für die verwendeten GitHub Actions.
- `docs/hormon-regler/index.html`: Hormon-Regler als eigenständige HTML-Seite, Kopie des Artefakts vom 19.12.2026 ohne dessen Plattform-Skript. Weiter Forschungsmodell mit zehn Hormonen, nicht das Paket (E7).

### Changed
- `tests/paket.py` vergleicht den Katalog ohne die Zeile mit dem Commit; ein Doku-Commit im Paket lässt den Test nicht mehr scheitern.

## [0.5.2] – 2026-12-20

### Added
- Hermes-Einstieg `plugin.yaml` und `__init__.py`. Ohne sie installiert Hermes 0.19.0 das Plugin zwar, lädt aber keinen Skill.
- `.claude-plugin/marketplace.json`: Installation in Claude Code über den Marktplatz.
- `tests/paket.py`: gleicht das Plugin mit einem Klon des Pakets ab (Stand, übernommene Skills, Katalog, 32 Rezepte der Dosierung gegen die Engine).

### Fixed
- `voice-hormones-dosierung`: Das Beispiel `reklamation` stimmte nicht. Mit `cortisol = 0.20` löst auch Stärke hoch keine `deeskalation` aus (Wert 0,50, Schwelle 0,60). Richtig ist `cortisol = 0.30`. Gefunden von `tests/paket.py`.
- Doku: Installation in Hermes und Claude Code beschreibt jetzt, was getestet ist.

## [0.5.1] – 2026-12-20

### Added
- `AGENTS.md` und `CLAUDE.md` mit den Regeln für die Arbeit am Repo.
- Projektdokumentation unter `docs/`: Architektur, Benutzung, Installation, Abhängigkeiten, Entwicklung, Entscheidungen, Prüfstand.
- Originale der arXiv-Recherche unter `docs/forschung/`.

### Changed
- `README.md` neu geschrieben.

## [0.5.0] – 2026-12-20

### Added
- `skills/voice-hormones-dosierung/references/forschung.md`: Kurzfassung der arXiv-Recherche vom 14.12.2026 (31 Arbeiten) samt Nachprüfung. Die Rechenbeispiele der Recherche sind mit voice-hormones 0.3.1 nachgerechnet.
- Dosierung und Agent: Ursache erst eingrenzen (Erkennen, Rechnen, Zustellen, Wirken), bevor Werte geändert werden.

### Changed
- Symptom-Tabelle: bei „bleibt zu lange“ und „springt hin und her“ zuerst fehlende oder doppelte Meldungen ausschließen.

## [0.4.0] – 2026-12-20

### Added
- Katalog `skills/voice-hormones-dosierung/references/katalog.md`: Hormone, Lagen mit Deltas und Regeln aller sechs eingebauten Profile, erzeugt mit `scripts/katalog.py` aus voice-hormones 0.3.1.
- Dosierung, Schritt 1: Einsatzfall erst über die Lagen analysieren (behalten, streichen, ergänzen), dann über die Hormone.

### Fixed
- Dosierung, nach Nachrechnen mit der Engine: `cortisol`-Grundwert 0,40 sperrt das Ziel-Profil nicht, er erschwert es. Drei Zeilen der Symptom-Tabelle hatten Schwellen, die nichts änderten (pushy 0,75, knapp 0,55, Ärger 0,55); berichtigt.

### Changed
- Feste Regel in Dosierung, Ablauf und Agent: Alle fünf Hormone stehen in jedem Profil; nicht benötigte werden auf null gesetzt, nie gelöscht.

## [0.3.0] – 2026-12-20

### Changed
- `voice-hormones-dosierung` neu geschrieben, passend zum Paket voice-hormones v0.3.1: fünf Hormone, Werte 0 bis 1, Wirkung nur über Regeln. Die frühere Fassung rechnete mit zehn Hormonen auf 0 bis 100 und mit Wechselwirkungen, die das Paket nicht hat.
- Agent `hormon-berater` und Skill `hormon-berater-anleitung` an dasselbe Modell angepasst.
- Skills `voice-hormones-profil`, `-anweisungen`, `-einbau`, `-hermes` aus voice-hormones v0.3.1 (Commit 3f9d3ba) übernommen, mit Verweisen auf die Dosierung. In `-einbau` die Hermes-Installation auf `hermes plugins install` berichtigt.

### Added
- Abschalten eines Hormons („auf null“) als geprüfter Ablauf: Grundwert 0,00 und Hormon aus den Deltas aller Lagen.
- Zuordnung Hormon-Regler → Paket und Weg für weitere Hormone aus dem Forschungs-Katalog.
- `plugin.json` im Format Agent Plugins 1.0.0 für Codex und Hermes, `scripts/pakete.sh`, `tests/check.py`.

## [0.2.0] – 2026-12-20

- Ein Plugin mit Agent und sechs Skills (nur als Datei verteilt).

## [0.1.0] – 2026-12-19

- Agent `hormon-berater` als einzelnes Plugin.

## [0.5.3]

Die Einbauanleitung beschreibt die Übergabe eines freigegebenen deutschen Profils an den Agenten-Wizard.
