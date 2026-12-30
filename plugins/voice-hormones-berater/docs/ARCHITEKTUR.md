# Architektur

## Was das Plugin ist

Text für Coding-Agenten, dazu ein kleiner Hermes-Einstieg (`__init__.py`), der die Skills anmeldet. Das Plugin rechnet nichts selbst und läuft nie in einem Gespräch mit. Es sagt einem Coding-Agenten (Claude, Codex, Hermes), wie er ein Hormon-Profil für das Paket [voice-hormones](https://github.com/dsactivi-2/voice-hormones) berät, schreibt und einbaut.

```
Mensch ──fragt──▶ Coding-Agent mit diesem Plugin ──schreibt──▶ Profil (TOML) + Einbau
                                                                    │
                                                                    ▼
                                              Ziel-Agent (LiveKit oder Hermes) mit Paket voice-hormones
```

## Wie das Paket rechnet

Das ist der Gegenstand der Beratung. Maßgeblich ist das Paket-Repo (`docs/PROFIL.md`, `src/voice_hormones/engine.py`).

```
Gesagtes ─▶ Modell meldet eine Lage + Stärke ─▶ Engine: abklingen, Deltas anwenden
                                                     │
                              fünf Werte 0..1 ◀──────┘
                                     │
                     erste passende Regel (Schwelle) ─▶ Profil ─▶ Hinweis an die Agentin
```

- **Fünf Hormone:** `cortisol`, `dopamin`, `oxytocin`, `adrenalin`, `gaba`. In allen Rollen gleich.
- **Lagen:** je Rolle verschieden, bei `stepsales_de` elf. Sie sind der Auslöser, die Hormone der Zähler.
- **Rechnung je Meldung:** `x_neu = begrenze(b + (x − b) × (1 − decay) + Δ × Stärkefaktor)`. Gerechnet wird nur bei einer Meldung.
- **Regeln:** Reihenfolge zählt, die erste passende gilt. Ein Hormon wirkt nur über eine Regel.
- **Sonderlagen:** `schlechte_nachricht` und `endgueltiges_nein` setzen feste Werte und ein endgültiges Profil.

## Bausteine

| Baustein | Art | Aufgabe | Herkunft |
|---|---|---|---|
| `hormon-berater` | Agent | führt das Beratungsgespräch, widerspricht bei Verstößen gegen die Mechanik | dieses Repo |
| `hormon-berater-anleitung` | Skill | Ablauf in neun Schritten, Zuständigkeiten | dieses Repo |
| `voice-hormones-dosierung` | Skill | Lagen und Hormone wählen, auf null setzen, Werte, Symptom → Änderung | dieses Repo |
| `references/katalog.md` | Nachschlagen | Hormone, Lagen mit Deltas und Regeln aller sechs eingebauten Profile | erzeugt aus dem Paket |
| `references/forschung.md` | Nachschlagen | Kurzfassung der arXiv-Recherche, Diagnose-Reihenfolge | dieses Repo, aus `docs/forschung/` |
| `voice-hormones-profil` | Skill | Profil-Datei kopieren, ändern, `pruefen`, `simulieren`, Szenarien | Paket-Repo |
| `voice-hormones-anweisungen` | Skill | Lage-Hinweise, Lagen-Texte, Prompt-Abschnitte | Paket-Repo |
| `voice-hormones-einbau` | Skill | Einbau in LiveKit-Agenten | Paket-Repo |
| `voice-hormones-hermes` | Skill | Gesprächslage in Hermes-Agenten | Paket-Repo |

## Zusammenspiel

```
hormon-berater-anleitung   (Landkarte)
        │
        ▼
voice-hormones-dosierung ──liest──▶ katalog.md, forschung.md
        │  liefert Entwurf: Lagen, aktive Hormone, Werte
        ▼  nach „bestätige“ des Owners
voice-hormones-profil ──▶ voice-hormones-anweisungen ──▶ voice-hormones-einbau  (LiveKit)
                                                     └─▶ voice-hormones-hermes  (Hermes)
```

Der Agent `hormon-berater` ist dieselbe Beratung als Gespräch. In Hermes und Codex gibt es keine Agenten-Dateien; dort übernehmen `hormon-berater-anleitung` und `voice-hormones-dosierung` seine Rolle.

## Hintergrundwissen ohne RAG

Die beiden Nachschlagedateien liegen im Skill und werden bei Bedarf gelesen. Ein Suchindex ist bei diesem Umfang (zwei Dateien, zusammen unter 400 Zeilen) nicht nötig. Die Originale der Recherche liegen unter `docs/forschung/` und werden vom Plugin nicht geladen.

## Der Hormon-Regler

Ein Artefakt außerhalb des Repos. Es zeigt ein Forschungsmodell mit zehn Hormonen von 0 bis 100 und Wechselwirkungen, die das Paket nicht rechnet. Es dient dazu, einen Charakter zu beschreiben. Die Übertragung auf das Paket steht in `voice-hormones-dosierung`, Abschnitt „Der Hormon-Regler“. Was das Paket tut, zeigt nur `simulieren`.

Der DS-Scripts-Wizard ab 1.3.0 übernimmt das freigegebene TOML-Profil über --hormonprofil in den versionierten Build. Das Berater-Plugin bleibt beim Entwickler.
