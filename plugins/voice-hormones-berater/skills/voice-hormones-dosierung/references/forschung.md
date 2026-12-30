# Forschung: was die arXiv-Recherche für die Dosierung bedeutet

Kurzfassung der Entscheidungsvorlage „Wie ein Gesprächszustand die nächste Antwort steuern kann“ (14.12.2026, 31 arXiv-Arbeiten, 12 im Volltext, 19 zunächst nur als Abstract) und ihrer Nachprüfung (`Verifikation.md`, `Vertiefung.md`, dort alle 19 im Volltext nachgelesen). Die Originale liegen im Rechercheordner „arXiv research voice agent“; dort stehen Fundstellen und Versionen. Die Rechenbeispiele unten sind am 20.12.2026 mit voice-hormones 0.3.1 nachgerechnet und stimmen.

## Kernaussagen

1. **Die fünf Werte vorerst behalten.** Die Literatur stützt die Trennung von beobachtetem Ereignis, internem Zustand, Handlungswahl und Ausdruck. Für genau diese fünf Werte, ihre Gewichte, die Schwellen und die Grenze von acht Hinweisen gibt es **keine direkte Validierung**. Mehr Hormone sind durch die Recherche nicht gedeckt.
2. **Erst prüfen, ob der richtige Hinweis in der nächsten Antwort wirkt.** Ein schlecht geschriebener Hinweis lässt sich leicht mit einem Erkennungsfehler, einer doppelten Meldung oder einer verspäteten Zustellung verwechseln. Ein Test mit vorgegebener Meldung grenzt die Ursache ein.
3. **Die Werte sind keine Messung.** Der Zustand misst weder biologische Konzentrationen noch die Gefühle der anrufenden Person. Gemeldet wird die Lage aus dem Gesagten, nie aus dem Stimmklang.
4. **Dynamik erst nach Diagnose ändern.** Andere Abklingraten, Trägheit oder getrennte Ein- und Austrittsschwellen sind Hypothesen (Sentipolis, Subaharan, beide nach Volltext abgeschwächt). Stärkere Glättung kann echte Wechsel verschleppen.

## Was jeder Wert praktisch fragt

| Wert | Frage für die Auswertung | Typischer Fehlschluss |
|---|---|---|
| `cortisol` | Soll der Agent Druck herausnehmen und ein Anliegen klären? | Skepsis automatisch als Ärger behandeln |
| `dopamin` | Ist ein konkreter nächster Schritt angebracht? | Eine Preisfrage als Zusage behandeln |
| `oxytocin` | Darf die Antwort persönlicher klingen? | Wärme mit Erlaubnis zum Duzen verwechseln |
| `adrenalin` | Wie knapp muss die Antwort ausfallen? | Bei Zeitdruck schneller und schwerer verständlich sprechen |
| `gaba` | Muss sich der Agent zurücknehmen oder aufhören? | Ein endgültiges Nein durch spätere positive Signale aufheben |

Die fünf Achsen mischen Gesprächsfortschritt, Handlungsgrenzen und Stil. Eine Umrechnung in PAD/VAD (Valenz, Aktivierung, Dominanz) wäre unbegründet.

## Eigenheiten der Rechnung, die Beratung oft übersieht

- **Der Takt ist die Meldung, nicht der Sprecherwechsel.** Ohne Tool-Aufruf wird nichts gerechnet, auch kein Abklingen. Ein anderer `decay` wirkt ohne neue Meldung nicht.
- **Ein ausdrückliches `neutral` verändert den Zustand**, kein Aufruf verändert ihn nicht.
- **Eine `neutral`-Meldung reicht oft nicht zur Rückkehr.** `zeitdruck → neutral → neutral`: Adrenalin 0,65 → 0,52 → 0,42, Profile `tempo → tempo → standard`.
- **Doppelte Meldung verlängert die Wirkung.** `zeitdruck → zeitdruck → neutral → neutral → neutral`: 0,65 → 0,96 → 0,74 → 0,57 → 0,46; kein zweiter Hinweis, aber eine neutrale Meldung mehr bis zur Rückkehr.
- **Hinweis-Budget.** Nach acht regulären Hinweisen (`max_hints`) bleibt das Profil stehen: Beim fünften Zeitdruck in Folge bleibt es trotz Adrenalin 0,79 bei `standard`. Endgültige Profile gehen weiter durch.
- **Wiederholter Ärger hält an.** `gereizt → neutral → gereizt → neutral`: `deeskalation → standard → deeskalation → deeskalation` (Cortisol 0,60 → 0,48 → 0,80 → 0,62).
- **Endgültig bleibt endgültig.** `endgueltiges_nein → kaufsignal → schlechte_nachricht`: `beenden → beenden → anteilnahme`.

## Diagnose-Reihenfolge vor jeder Wertänderung

Aus dem Prüfplan der Recherche. Bei einer Beschwerde über das Verhalten in dieser Reihenfolge klären, wo der Fehler liegt:

1. **Erkennen:** Meldet das Modell die richtige Lage, in der richtigen Stärke, und bei Gegenproben gar nichts?
2. **Rechnen:** Führt die Soll-Meldung in der Engine zum erwarteten Profil (`simulieren`)?
3. **Zustellen:** Kommt der Hinweis an, einmal, und gilt der neueste?
4. **Wirken:** Folgt die erste Antwort nach der Zustellung dem Hinweis? Mit vorgegebenem korrektem Hinweis und mit ausgeschaltetem Modul gegenprüfen.
5. **Gesamtablauf:** Erst danach mit frei entscheidendem Modell testen.

Nur ein Fehler in Stufe 2 ist ein Fall für Grundwerte, Deltas oder Schwellen. Stufe 1 ist ein Fall für die Texte der Lagen, Stufe 3 für den Einbau, Stufe 4 für die Hinweise.

## Befunde, die einzelne Empfehlungen tragen

| Empfehlung | Stand nach Volltext | Quelle |
|---|---|---|
| Strategie vor Formulierung prüfen | gehalten | EmoFSM, arXiv 2504.11837 |
| Stärke getrennt von der Lage bewerten; Aktivierung wird schlechter geschätzt als Valenz | gehalten | PAIR, arXiv 2610.07523 |
| Feste Rolle mit dynamischen Promptteilen kommt dem Paket am nächsten | gehalten, mit Korrektur: 73,39 % ist keine exakte Trefferquote | Pielage et al., arXiv 2602.22157 |
| Passende Worte und passende Sprechweise können auseinanderfallen | gehalten | HumDial-EIBench, arXiv 2604.11594 |
| Einem Hinweis genau eine vorrangige Handlung und ein hörbares Ziel geben | gehalten | VStyle, arXiv 2509.09716; ProEmo, arXiv 2501.06276 |
| Ein Kaufsignal verleiht keine Abschlussberechtigung | gehalten | CSales, arXiv 2504.08754 |
| Verneinung und Zahlen nach Transkriptionsfehlern gesondert prüfen („nicht mehr anrufen“) | gehalten | arXiv 2610.17619 |
| Zwei Abklingraten oder Trägheit als Standard | abgeschwächt, nur nach beobachtetem Pendeln offline vergleichen | Sentipolis, arXiv 2601.18027; arXiv 2601.16087 |
| Getrennte Ein- und Austrittsschwellen | Hypothese, nicht getestet | arXiv 2605.12838 |
| Druck und Grenzverletzungen separat prüfen; kein Beleg für biologisch realistische Hormone | gehalten | CCN, arXiv 2604.01576 |

## Grenzen

- Die Recherche hat keine Telefonate, keine Live-Tests und keine Rechtsprüfung gemacht. Die Evidenz ist überwiegend Text- oder Simulationsforschung.
- Offen bleibt, ob ein Modell die Lage über ein Tool zuverlässig selbst meldet.
- Emotionserkennung aus der Stimme ist im Arbeitskontext nach EU AI Act heikel; das Paket wertet keine Stimme aus, und das soll so bleiben.
