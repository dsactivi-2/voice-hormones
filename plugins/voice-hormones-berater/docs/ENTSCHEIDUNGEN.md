# Entscheidungen

Kurz, mit Datum und Grund. Entschieden von Denis, wenn nicht anders vermerkt.

## E1 · Ein Plugin für alles (2026-12-20)

Agent, Dosierung, Ablauf und die vier Skills des Pakets liegen in einem Plugin. Grund: eine Installation statt eines Plugins plus einzelner Skills, die doppelt in der Liste standen.

Folge: Die vier Skills des Pakets sind hier eine Kopie. Sie werden im Paket-Repo gepflegt und hierher übernommen.

## E2 · Fünf Hormone, nicht mehr (2026-12-20)

Das Plugin berät auf dem Modell des Pakets: `cortisol`, `dopamin`, `oxytocin`, `adrenalin`, `gaba`.

- Im Raum standen 16 Hormone. Geprüft wurden `voice-hormones` (alle Branches und Tags), `stepsales-agent-lab` (beide Branches), `Dinko_pet_13_hormoni` (alle Branches) und `StepSales_v2`: überall fünf.
- Die arXiv-Recherche vom 14.12.2026 empfiehlt, die fünf Werte vorerst zu behalten. Für sie gibt es keine direkte Validierung, für weitere auch nicht.
- Vorläufige Lesart der 16: fünf Hormone plus elf Lagen in `stepsales_de`. Von Denis als „kann gut sein“ bestätigt, nicht abschließend.

Wird eine Liste mit 16 Hormonen gefunden, wird sie gegen Paket und Recherche geprüft und diese Entscheidung neu getroffen.

## E3 · Alle fünf stehen immer im Profil (2026-12-20)

Ein nicht benötigtes Hormon wird auf null gesetzt, nicht gelöscht. Grund: gleicher Aufbau aller Profile, und das Hormon lässt sich später wieder einschalten.

„Auf null“ heißt Grundwert 0,00 **und** das Hormon aus den Deltas aller Lagen. Geprüft: Nur der Grundwert reicht nicht, `zeitdruck:hoch` führt dann weiter zu `tempo`.

## E4 · Einsatzfall erst über die Lagen, dann über die Hormone (2026-12-20, Vorschlag Claude)

Die Lagen sind je Rolle verschieden, die Hormone nicht. Die Anpassung an einen Einsatzfall läuft deshalb zuerst über Behalten, Streichen und Ergänzen von Lagen.

## E5 · Diagnose vor Wertänderung (2026-12-20, aus der Recherche)

Bei einer Beschwerde wird erst eingegrenzt: Erkennen, Rechnen, Zustellen, Wirken. Nur ein Fehler in der Rechnung ist ein Fall für Grundwerte, Deltas und Schwellen.

## E6 · Hintergrundwissen als Dateien, kein RAG (2026-12-20, Vorschlag Claude)

Katalog und Kurzfassung der Recherche liegen als Nachschlagedateien im Dosierungs-Skill. Grund: zwei Dateien mit zusammen unter 400 Zeilen brauchen keinen Suchindex, und der Katalog wird direkt aus dem Paket erzeugt.

## E7 · Der Hormon-Regler bleibt Forschungsmodell (2026-12-20, offen)

Der Regler zeigt zehn Hormone von 0 bis 100. Er wurde nicht auf das Paket umgebaut. Die Skills sagen ausdrücklich, dass er nicht vorhersagt, was das Paket tut. Ob er umgebaut wird, ist nicht entschieden.

## E8 · Repo öffentlich (2026-12-20)

Vorerst öffentlich.
