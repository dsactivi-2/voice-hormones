---
name: hormon-berater-anleitung
description: Ablauf und Zuständigkeiten für die Arbeit an einem voice-hormones-Profil – in welcher Reihenfolge Beratung, Dosierung, Profil, Hinweise und Einbau kommen und welcher Skill wann dran ist. Verwenden am Anfang jeder Arbeit an einem Hormon-Profil, bei „wie nutze ich den Hormon-Berater“, „wie gehe ich vor“, „was kommt als Nächstes“ oder wenn unklar ist, welcher voice-hormones-Skill zuständig ist.
---

# Hormon-Berater: Ablauf und Zuständigkeiten

Dieses Plugin deckt den Weg von „welche Hormone braucht mein Agent?“ bis zum eingeschalteten Profil ab. Dieser Skill ist die Landkarte. Das Fachwissen steht in den genannten Skills.

## Bausteine

| Baustein | Art | Zuständig für |
|---|---|---|
| `hormon-berater` | Agent | Beratungsgespräch: Auswahl, Werte, Diagnose, mit Begründung und Widerspruch |
| `voice-hormones-dosierung` | Skill | Einsatzfall analysieren: welche Lagen, welche Hormone, auf null setzen, Grundwerte, Deltas, Schwellen, Symptom → Änderung; Katalog aller eingebauten Profile unter `references/katalog.md`, Kurzfassung der arXiv-Recherche unter `references/forschung.md` |
| `voice-hormones-profil` | Skill | Profil-Datei kopieren, ändern, `pruefen`, `simulieren`, Szenarien |
| `voice-hormones-anweisungen` | Skill | Lage-Hinweise, Lagen-Texte, Prompt-Abschnitte |
| `voice-hormones-einbau` | Skill | Paket in einen LiveKit-Agenten einbauen |
| `voice-hormones-hermes` | Skill | Gesprächslage in einen Hermes-Agenten einbauen und anpassen |

Außerhalb des Plugins: das Paket-Repo `dsactivi-2/voice-hormones` (maßgeblich, `docs/PROFIL.md`, `docs/EINBAU.md`), das Artefakt „Hormon-Regler“ und das Sheet „Hormon-Katalog voice-hormones“.

## Ablauf

1. **Ziel klären.** Rolle (Telesales, Support, Recruiting …), Kanal (Telefon oder Chat), Plattform (LiveKit oder Hermes), gewünschtes Auftreten in einem Satz. Fehlt etwas, danach fragen, bevor Werte genannt werden.
2. **Ausgangsprofil wählen.** Eingebautes Profil zur Rolle (`voice-hormones-profil`, Schritt 1). Passt es unverändert, ist die Beratung hier zu Ende.
3. **Dosieren.** Mit `voice-hormones-dosierung`: erst die Lagen (behalten, streichen, ergänzen), dann die fünf Hormone (alle bleiben im Profil, nicht benötigte auf null), dann Grundwerte, Deltas und Schwellen. Für ein längeres Gespräch den Agenten `hormon-berater` nehmen.
4. **Vorlegen.** Ergebnis als Block im Format aus `voice-hormones-dosierung`, gekennzeichnet als ENTWURF mit Datum. Über Profile entscheidet der Owner des Agenten. Ohne sein „bestätige“ wird nichts eingetragen und nichts eingeschaltet.
5. **Profil schreiben.** Mit `voice-hormones-profil`: Kopie anlegen, eine Änderung nach der anderen, nach jeder `simulieren`, am Ende `pruefen`.
6. **Hinweise schreiben.** Mit `voice-hormones-anweisungen`, wenn sich Ton oder Verhalten in einem Profil ändern soll.
7. **Einbauen.** LiveKit: `voice-hormones-einbau`. Hermes: `voice-hormones-hermes`. Neu eingebaut ist immer zuerst ausgeschaltet.
8. **Prüfen.** Drei Verläufe mit `simulieren` und danach im Gespräch: glatt, harter Einwand, Beleidigung. Dazu die Szenarien mit Falle und Gegenproben aus `voice-hormones-profil`.
9. **Nachstellen.** Bei Beschwerden erst die Ursache eingrenzen (Erkennen, Rechnen, Zustellen, Wirken; `voice-hormones-dosierung`, Schritt 4). Nur wenn es an der Rechnung liegt, zurück zu Schritt 3. Eine Änderung, dann wieder prüfen.

## Einstieg nach Anliegen

- Neuer Agent, noch kein Profil → ab Schritt 1.
- Profil läuft, Agent klingt falsch → Schritt 9.
- „Dieses Hormon brauche ich nicht“ → `voice-hormones-dosierung`, Schritt 2.
- „Diese Situation erkennt der Agent nicht“ oder „diese Lage kommt bei uns nie vor“ → `voice-hormones-dosierung`, Schritt 1, Lagen.
- Werte sind freigegeben, es fehlt die Technik → Schritt 5 oder 7.
- Reine Wissensfrage („was macht gaba?“) → `voice-hormones-dosierung`, ohne den ganzen Ablauf.

## Feste Regeln

- `stepsales_de` wird nie geändert, nur kopiert.
- Alle fünf Hormone stehen in jedem Profil. Nicht benötigte werden auf null gesetzt, nie gelöscht.
- Die Sonderlagen `schlechte_nachricht` und `endgueltiges_nein` und die endgültigen Profile bleiben, wie sie sind.
- Keine Secrets, keine echten Personen, keine echten Gespräche in Profilen oder Tests.
- Der Hormon-Regler zeigt das Forschungsmodell, nicht das Paket. Was das Paket tut, zeigt nur `simulieren`.
