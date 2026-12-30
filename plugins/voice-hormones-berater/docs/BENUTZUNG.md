# Benutzung

Für Menschen, die mit dem Plugin ein Hormon-Profil beraten, schreiben und einbauen lassen.

## In einem Satz

Du sagst Rolle, Kanal, Plattform und gewünschtes Auftreten. Der Berater schlägt Lagen, Hormone und Werte vor. Nach deinem „bestätige“ wird das Profil geschrieben, geprüft und eingebaut.

## Was du sagst, was greift

| Du sagst | Es greift |
|---|---|
| „Wie gehe ich beim Hormon-Profil vor?“ | `hormon-berater-anleitung` |
| „Berate mich: welche Hormone und Lagen braucht mein Support-Bot im Chat?“ | Agent `hormon-berater` |
| „Adrenalin brauche ich hier nicht, setz es auf null.“ | `voice-hormones-dosierung`, dann `voice-hormones-profil` |
| „Die Lage Kaufsignal kommt bei uns nie vor.“ | `voice-hormones-dosierung`, Schritt 1 |
| „Mein Telesales-Agent wirkt pushy, was ändere ich?“ | `voice-hormones-dosierung`, Schritt 4 |
| „Trag die Werte ins Profil ein und simuliere.“ | `voice-hormones-profil` |
| „Schreib den Hinweis für das Wärme-Profil neu.“ | `voice-hormones-anweisungen` |
| „Bau das in meinen LiveKit-Agenten ein.“ | `voice-hormones-einbau` |
| „Gib meinem Hermes-Bot eine Gesprächslage.“ | `voice-hormones-hermes` |

In Hermes den Skill mit Namen nennen, zum Beispiel: „Lade `voice-hormones-berater:voice-hormones-dosierung` und berate mich zu …“.

## Der übliche Weg

1. **Ziel nennen.** Rolle (Telesales, Support, Recruiting …), Kanal (Telefon oder Chat), Plattform (LiveKit oder Hermes), Auftreten in einem Satz.
2. **Ausgangsprofil.** Der Berater nennt das passende eingebaute Profil. Passt es unverändert, ist die Beratung fertig.
3. **Lagen.** Welche Situationen kommen bei dir vor, welche nie, welche fehlen?
4. **Hormone.** Alle fünf bleiben im Profil. Was du nicht brauchst, wird auf null gesetzt.
5. **Entwurf.** Du bekommst einen Block mit Ausgangsprofil, Lagen, aktiven und auf null gesetzten Hormonen, geänderten Werten, Erwartung und Prüfung.
6. **Freigabe.** Mit „bestätige“. Vorher wird nichts geschrieben und nichts eingeschaltet.
7. **Schreiben und prüfen.** `pruefen` muss OK melden, `simulieren` zeigt die Wirkung.
8. **Einbauen.** Neu eingebaut ist immer zuerst aus.
9. **Testen.** Drei Gespräche: glatt, harter Einwand, Beleidigung.

## Wenn der Agent falsch klingt

Nicht sofort an den Werten drehen. Erst klären, wo es hakt:

| Stufe | Frage | Wenn nein, zuständig |
|---|---|---|
| Erkennen | Meldet das Modell die richtige Lage und Stärke? | Texte der Lagen (`voice-hormones-anweisungen`) |
| Rechnen | Führt die richtige Meldung zum richtigen Profil? | Werte, Deltas, Schwellen (`voice-hormones-dosierung`) |
| Zustellen | Kommt der Hinweis an, einmal, rechtzeitig? | Einbau |
| Wirken | Folgt die Antwort dem Hinweis? | Hinweis-Text (`voice-hormones-anweisungen`) |

„Rechnen“ klärst du in einer Minute: die Lagen aus dem Gespräch in `simulieren` geben. Stimmt das Profil dort, liegt es nicht an den Werten.

## Ein Hormon auf null setzen

Den Grundwert auf 0,00 zu stellen reicht allein nicht, weil die Lagen den Wert weiter anheben. Dazu muss das Hormon aus den Deltas aller Lagen heraus. Der Block des Hormons bleibt im Profil stehen, damit du es später wieder einschalten kannst. `cortisol` und `gaba` bleiben immer aktiv.

## Der Hormon-Regler

Das Artefakt [Hormon-Regler](https://claude.ai/artifact/9FJ9NegKyQT6DDYyMzfj5r) hilft, einen Charakter in Worte zu fassen. Es zeigt zehn Hormone von 0 bis 100 aus der Forschung, das Paket hat fünf von 0 bis 1. Reglerwerte nie eins zu eins ins Profil übernehmen; die Übertragung steht im Dosierungs-Skill.

## Grenzen

- Der Berater schlägt vor, du entscheidest. `stepsales_de` wird nie geändert, nur kopiert.
- Simulation zeigt, welches Profil gilt. Wie es klingt, zeigt nur ein Gespräch.
- Keine echten Personen, Gespräche oder Transkripte in Profilen und Tests.

Der DS-Scripts-Wizard ab 1.3.0 übernimmt das freigegebene TOML-Profil über --hormonprofil in den versionierten Build. Das Berater-Plugin bleibt beim Entwickler.
