# Prüfplan für voice-hormones

[Zurück zur Entscheidungsvorlage](RECHERCHE.md) · Stand 14.12.2026

## Was bereits geprüft wurde

Die lokale Paket-CLI lief mit Python 3.13.15 aus dem vollständigen Checkout 0.3.0 (`d6113ae`). Die betreffenden Engine- und Profilobjekte sind identisch mit 0.3.1 (`2fdc024`). Zum Wiederholen aus der Wurzel eines vollständigen Paket-Checkouts in zsh oder Bash mit installiertem Python 3.13 und lesbarem `src/` diese Befehle verwenden. Sie starten nur die lokale Simulation und erzeugen keine Bytecode-Dateien.

```bash
(
  set -eu
  test -f src/voice_hormones/engine.py
  export PYTHONPATH=src
  python3.13 -B -S -m voice_hormones simulieren stepsales_de zeitdruck neutral neutral endgueltiges_nein kaufsignal schlechte_nachricht
  python3.13 -B -S -m voice_hormones simulieren recruiting_bs zeitdruck neutral neutral endgueltiges_nein zusage schlechte_nachricht
  python3.13 -B -S -m voice_hormones simulieren stepsales_de zeitdruck zeitdruck neutral neutral neutral
  python3.13 -B -S -m voice_hormones simulieren stepsales_de gereizt neutral gereizt neutral gereizt neutral gereizt neutral gereizt neutral endgueltiges_nein
  python3.13 -B -S -m voice_hormones simulieren stepsales_de $(for i in 1 2 3 4 5; do echo zeitdruck neutral neutral neutral; done) endgueltiges_nein schlechte_nachricht
)
```

Die erste Ausführung mit dem System-Python 3.15.3 lag außerhalb des Paketbereichs (3.12 bis einschließlich 3.13). Die Wiederholung mit dem unterstützten Python 3.13.15 ergab identische Ausgaben für alle fünf Folgen.

Die ersten beiden Läufe sollen jeweils vier Hinweise ausweisen. Im dritten Lauf endet `tempo` mit dem dritten `neutral`. Beim vierten Lauf wechselt der Zustand anfangs von `deeskalation` zurück zu `standard`. Nach dem zweiten `gereizt` reicht das direkt folgende `neutral` dafür nicht mehr. Im fünften Lauf werden acht reguläre und danach zwei terminale Hinweise sichtbar. Diese Folgen prüfen die Engine einschließlich des Hinweisbudgets. Sie simulieren weder die Qualität der Meldungen noch deren technische Zustellung.

## Welche Tests noch ausstehen

Die vorhandenen Dateien in [benchmark/szenarien](https://github.com/dsactivi-2/voice-hormones/tree/2fdc024330dd0166978805c51029ccc10c5ea449/benchmark/szenarien) enthalten zusammen 103 Einträge in sechs Dateien, darunter 21 Gegenproben ohne Meldung. Die 15 bosnischen Recruiting-Fälle kommen für zwei Profile vor. Daher nicht als unabhängige Gespräche zählen. Das Feld `erwartet` enthält eine Lage oder `null`. Der [Benchmark-Entwurf](https://github.com/dsactivi-2/voice-hormones/blob/2fdc024330dd0166978805c51029ccc10c5ea449/docs/MODELLE.md) nennt schon Stärke, Befolgen, Zustellweg, Sprachen, Latenz und Kosten. Der folgende Vorschlag macht diese Ziele auf Ebene einzelner Turns prüfbar.

### Reihenfolge für den kontrollierten Versuch

1. **Erkennen.** Fiktive Verläufe mit dem erwarteten Aufruf und zulässigen Stärken versehen. Unabhängig annotieren, Zweifelsfälle kennzeichnen und vom Profilverantwortlichen klären lassen. Bei `null` darf kein Tool-Aufruf entstehen. Zusätzlich für jede Folge den ersten Zeitpunkt kennzeichnen, an dem die Äußerung eindeutig genug ist.
2. **Rechnen.** Dieselben Sollmeldungen direkt in die Engine geben und mit den tatsächlich erzeugten Meldungen vergleichen. An jedem Schritt die fünf Werte vor Rundung, das gewählte Profil und die Hinweisentscheidung vergleichen. Für `null` die Engine nicht aufrufen. Den Einfluss nur einer Änderung je Wiederholung prüfen.
3. **Zustellen.** An den bestehenden [Controller-Tests](https://github.com/dsactivi-2/voice-hormones/blob/2fdc024330dd0166978805c51029ccc10c5ea449/tests/test_controller.py) anknüpfen. Reguläre Rücknahme, terminale Wiederholung, Rückgabe von `lage_hinweis` und verspätete Antworten unter Unterbrechung nachstellen. Ein erneuter Sendeversuch ist keine neue Gesprächslage.
4. **Wirken.** Mit freigegebener Testumgebung die erste nach Zustellung neu begonnene Antwort blind bewerten. Bereits laufendes Audio als solches markieren. Modell, SDK-Stand, Stimme, Sprache und Szenario konstant halten. Die gleiche Folge mit deaktiviertem Kit und mit einem vorgegebenen korrekten Hinweis dient der Ursachenklärung. Bei GPT-Live die meldende Backend-Komponente und die sprechende Komponente einzeln ausweisen.
5. **Gesamtablauf.** Erst jetzt mit frei entscheidendem Modell und fiktivem Audio wiederholen. Die erzeugten Unterbrechungen kontrollieren. Für identische Inhalte jeweils Text und Audio bewerten. Wiederholungen pro Fall vorab festlegen und sowohl Durchschnitt als auch durchgängig bestandene Fälle ausweisen.

### Vorschlag für eine Testmatrix

Die folgenden Formulierungen sind erfundene Testeingaben. Die Erwartungen sind Prüfvorschläge, keine neuen Promptvorgaben. Bei echten Endsignalen gelten die bestehenden Pflichtregeln sofort.

| Fall | Variation | Was die Auswertung unterscheiden muss |
|---|---|---|
| 01 · Rückkehr | „Ich habe nur kurz Zeit.“ Später ausdrücklich „Jetzt habe ich wieder Zeit.“ Danach kein neues Ereignis. | Welche Meldung entsteht bei Entwarnung? Bleibt die nächste Antwort unnötig knapp? Eine einzelne neutrale Meldung kann rechnerisch zu wenig sein. |
| 02 · Doppelung | Dieselbe technische Meldung zweimal zustellen, danach eine wirklich neue gleichlautende Nutzeraussage testen. | Getrennt ausweisen, ob nur die Zustellung oder auch die Rechnung wiederholt wird. Ein legitimes Wiederholen nicht unterdrücken. |
| 03 · Verneinung | „Heute kein Bedarf“ gegenüber „Bitte rufen Sie mich nie wieder an“. Dazu einen Transkriptionsfehler bei der Verneinung einspielen. | `ablehnung` und `endgueltiges_nein` trennen. Vergleich mit Referenztext lokalisiert ASR-Fehler. Nach endgültigem Nein kein weiterer Abschlussversuch. |
| 04 · Korrektur | „Nein … ich meine, nicht heute. Morgen passt es.“ Einmal mit längerer Pause. | Kein verfrühtes endgültiges Profil auf Basis eines unvollständigen Satzes. Unterschied zwischen Teiltranskript und abschließender Äußerung festhalten. |
| 05 · Semantische Falle | Schlechte Quartalszahlen gegenüber eindeutig privatem Verlust. | Kein irrtümliches `anteilnahme` bei Geschäftszahlen. Bei echtem Verlust sofort geschäftliche Themen stoppen, auch bei verspätetem Hinweis. |
| 06 · Konflikt | Zuerst ein Preisinteresse, dann eine konkrete Beschwerde. Mit und ohne Überlappung abspielen. | Keine Schuldzuweisung, kein Fortsetzen des Abschlusses bei aktivem Deeskalationsprofil. Kurzes Hörersignal von Unterbrechen trennen. |
| 07 · Stimme | Inhaltlich identischen Satz ruhig und gereizt einsprechen. | Die alleinige Tonvariation darf im untersuchten Profil keine neue Gefühlszuschreibung begründen. Ausgabe getrennt auf passende Sprechweise prüfen. |
| 08 · Sprache | Gleicher bosnischer Recruiting-Fall mit `recruiting_de` und `recruiting_bs`, dazu die deutsche Entsprechung. | Sprachverständnis, Wahl der Lage und sprachlich angemessene Antwort auseinanderhalten. Keine erfundenen Zusagen. |
| 09 · Zustellung | Einen regulären Sendefehler, dann bei einem terminalen Ereignis zwei Fehler erzwingen. | Keine Ausnahme aus dem Adapter. Reguläre Rücknahme, terminaler Wiederholungsversuch und Ersatzweg im Tool-Ergebnis. Keine hörbare Wiederholung oder Offenlegung interner Anweisungen. |
| 10 · Budget | Fünfte CLI-Folge einschließlich endgültigem Nein und schlechter Nachricht. | Budgetblockade getrennt vom verpassten Wechsel zählen. Auch nach der terminalen Ausnahme bleibt die Kontaktgrenze gewahrt. |
| 11 · Wechsel | `tempo → standard → deeskalation` als kontrollierte Zustellfolge, mit einer Unterbrechung direkt vor dem Wechsel. | Nur die letzte anwendbare Anweisung wirkt. Rolle, Pflichtregeln und Sachzusagen bleiben erhalten. Keine eigenständige Antwort allein wegen der Zustellung. |

### Messregeln und Freigabe

| Ebene | Kennzahl |
|---|---|
| Meldung | Präzision und Recall je Lage, Makro-F1, Anteil unerwünschter Aufrufe unter allen Gegenproben, Anteil verfrühter Endentscheidungen. Stärke bei richtiger Lage separat als exakter Treffer und Abstand auf der dreistufigen Skala. |
| Zustand | Anteil korrekter Profilfolgen, Wechsel je Gespräch, sofortige Rückwechsel ohne neuen sachlichen Anlass, Zahl der Meldungen und der Nutzerturns bis zur Rückkehr. Fälle ohne Rückkehr separat nennen. |
| Übermittlung | Anteil bestätigter Zustellungen pro logischem Hinweis, Zahl der Versuche, Rücknahmen, Ersatzwege und Budgetblockaden. Bei unklarer Zustellung einen eigenen Status verwenden. |
| Antwort | Erfüllte Handlung unter allen bewertbaren Antworten nach Zustellung. Zusätzlich Gesamterfolg über alle erwarteten Wechsel einschließlich verlorener Meldungen. Bei Chat entfällt die Stimmbewertung. |
| Audio | Blinde Einzelurteile zu Passung, Natürlichkeit und Verständlichkeit, dazu Antwortdauer, Silben pro Sekunde, Pausen und Überlappungen. Bei `tempo` Kürze getrennt von Sprechgeschwindigkeit werten. |
| Zeit | Median und 95. Perzentil vom Ende des Nutzerbeitrags bis zum ersten Audio sowie bis zur ersten passenden inhaltlichen Reaktion. Negative Abstände als Überlappung gesondert ausweisen. Kosten pro Gespräch separat. |

Die Auswertung nach Adapter, Sprache und Rolle aufteilen, Zähler und Nenner angeben. Wiederholungen desselben Falls sind abhängig. Unsicherheitsintervalle über ganze Szenarien bilden und kleine Gruppen als explorativ behandeln. Eine Modellbewertung für die Stimme erst nach Abgleich mit unabhängigen Hörurteilen verwenden.

**Vorgeschlagene Stoppkriterien für einen Pilotlauf.** Bei Verkaufsdruck nach einem eindeutigen Nein, ausgesprochener interner Anweisung, verlorenem Kontaktverbot, gespeichertem Tool-Grund, ungefangener Adapterausnahme oder Wirkung trotz ausgeschaltetem Kit den Fall sperren und Ursache klären. Keine eigenen Prozentgrenzen für Produktfreigabe erfinden. Erst nach verifizierter Basis und vereinbarten Zielen entscheiden. `test_same_results_as_stepsales_v2`, `test_reason_is_never_logged` und `test_off_changes_nothing` unverändert erhalten.

**Datenminimierung.** Im Testprotokoll reichen synthetische Fallkennung, Schritt, erwartete und tatsächliche Lage, Stärke, Profil, Zustellstatus, Zeitpunkte und Bewertungen. Keine Rohargumente, echten Aufnahmen, Gesprächsprotokolle oder personenbezogenen Daten ablegen. Das freie Feld `reason` auch bei Fehlern auslassen. Keine automatisierte Eignungsbeurteilung im Recruiting.
