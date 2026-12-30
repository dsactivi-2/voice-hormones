# Wie ein Gesprächszustand die nächste Antwort steuern kann

**Entscheidungsvorlage für voice-hormones · 14. Dezember 2026**  
31 arXiv-Arbeiten aus sieben Bereichen, davon 12 im Volltext und 19 mit dem Lesestatus „abstract only“. [Suchprotokoll und Werkzeugliste](SUCHPROTOKOLL.md) · [Prüfplan mit Testfällen](PRUEFPLAN.md)

## Empfehlung

**Die fünf Werte vorerst behalten und zuerst prüfen, ob der richtige Hinweis in der nächsten Antwort wirkt.** Im Paket lässt sich ein Gestaltungsfehler im Hinweis leicht mit einem Erkennungsfehler, einer doppelten Meldung oder einer verspäteten Zustellung verwechseln. Ein Test mit vorgegebener Meldung grenzt die Ursache ein. Erst wenn dieser Test gelingt, lohnt sich die Bewertung des gesamten Gesprächs mit frei entscheidendem Modell.

Die Literatur stützt die Trennung zwischen beobachtetem Ereignis, internem Zustand, Handlungswahl und Ausdruck. Am nächsten kommt ein deutscher Textversuch mit fester Rolle und dynamischen Promptteilen [Pielage et al.](https://arxiv.org/abs/2602.22157v1). Die Sprachstudien zeigen, dass passende Worte und passende Sprechweise auseinanderfallen können [HumDial-EIBench](https://arxiv.org/abs/2604.11594v2). Für genau diese fünf Werte, ihre Gewichtung, die Schwellen, acht reguläre Hinweise oder den Vorteil eines einzigen Hinweises je Wechsel fand sich **keine direkte Validierung**. Auch die zuverlässige Selbstmeldung über ein schreibendes LLM-Tool bleibt offen.

### Welche Entscheidung die Befunde nahelegen

| Priorität | Entscheidung für das Paket | Begründung und Gegenprobe |
|---|---|---|
| 1 | Die vorhandenen Szenarien um Ereignisfolgen erweitern. Für jeden Schritt Meldung, Stärke, Profil, Zustellung und nächste Antwort getrennt bewerten. | [EmoFSM](https://arxiv.org/abs/2504.11837v3) trennt Strategie von Formulierung. [PAIR](https://arxiv.org/abs/2610.07523v1) zeigt schwächere Schätzung der Aktivierung als der Valenz. Dieselbe korrekte Lage mit verschiedener Stärke kann andere Übergänge auslösen. |
| 2 | Den Unterschied zwischen keiner Meldung, explizitem `neutral` und technischer Wiederholung sichtbar machen. | Die lokale Rechnung unten zeigt, wie die Meldehäufigkeit die Erholung verändert. [Pielage et al.](https://arxiv.org/abs/2602.22157v1) trennen neues Signal, bisherigen Zustand und Ausgangslage. Ob Dopplungen im Betrieb vorkommen, ist offen. |
| 3 | Je Zustellweg testen, welcher Hinweis tatsächlich gilt. Einen Wechsel zurück zu `standard` sowie eine Unterbrechung einschließen. | [F-Actor](https://arxiv.org/abs/2601.11329v3) zeigt sehr unterschiedliche Kontrollierbarkeit einzelner Gesprächsmerkmale. Sein Präfix steht vor dem Dialog. Über die Annahme nachgereichter LiveKit-Anweisungen sagt das Experiment nichts aus. |
| 4 | Einem freigegebenen Hinweis genau eine vorrangige Handlung und ein hörbares Ziel zuordnen. Erst die vorhandenen Texte daran messen. | [VStyle](https://arxiv.org/abs/2509.09716v2) zeigt Schwierigkeiten bei kombinierten Vorgaben. [ProEmo](https://arxiv.org/abs/2501.06276v1) zeigt, dass automatische Erkennbarkeit und Hörurteil unterschiedliche Varianten bevorzugen. Die optimale Anzahl von Merkmalen wurde für dieses Paket nicht bestimmt. |
| 5 | Erst bei dokumentiertem Pendeln oder zu später Rückkehr alternative Regeln offline untersuchen. | Unterschiedliche Zeitskalen und Trägheit sind plausible Versuche aus [Sentipolis](https://arxiv.org/abs/2601.18027v2) und [Subaharan](https://arxiv.org/abs/2601.16087v1), beide **abstract only**. Eine stärkere Glättung kann echte Wechsel verschleppen. |

## Was die Werte bedeuten

Das Modell meldet die **Gesprächslage**. Die Engine berechnet daraus einen Zustand für die Antwortsteuerung. Der Zustand ist keine Messung biologischer Konzentrationen oder der Gefühle der anrufenden Person. Die Regeltexte in `stepsales_de` und `recruiting_bs` binden die Meldung an den Gesprächsinhalt. Eine Emotion aus dem Stimmklang abzuleiten wäre damit unvereinbar. Die Stimme des Agenten lässt sich dennoch als **Ausgabe** bewerten.

| Wert im Paket | Praktische Frage für die Auswertung | Typischer Fehlschluss |
|---|---|---|
| `cortisol` | Soll der Agent Druck herausnehmen und ein Anliegen klären? | Skepsis automatisch als Ärger bezeichnen |
| `dopamin` | Ist ein konkreter nächster Schritt angebracht? | Eine Preisfrage als Zusage behandeln |
| `oxytocin` | Darf die Antwort persönlicher klingen? | Wärme mit einer Erlaubnis zum Duzen verwechseln |
| `adrenalin` | Wie knapp muss die Antwort ausfallen? | Bei Zeitdruck schneller und schwerer verständlich sprechen |
| `gaba` | Muss sich der Agent zurücknehmen oder aufhören? | Ein endgültiges Nein durch spätere positive Signale aufheben |

PAD bzw. VAD beschreiben Befinden entlang von Wohlgefühl bzw. Valenz, Aktivierung und Dominanz. Die fünf Paketachsen mischen dagegen Gesprächsfortschritt, Handlungsgrenzen und Stil. Ein Ersatz durch PAD würde etwa die Unterscheidung zwischen hohem Interesse und Erlaubnis zum Fortfahren nicht von selbst lösen. Eine eindeutige Umrechnung wäre unbegründet.

## Was lokal nachweisbar ist

**Geprüfter Stand.** Im Arbeitsordner lag ein separates Rechercheprojekt. Der lokale Hauptcheckout von `dsactivi-2/voice-hormones` stand bei 0.1.0 (`c484ceb`). Für die Analyse maßgeblich sind die zusätzlich lokal verfügbaren Stände [0.3.1](https://github.com/dsactivi-2/voice-hormones/tree/2fdc024330dd0166978805c51029ccc10c5ea449) und [0.3.0](https://github.com/dsactivi-2/voice-hormones/tree/d6113aefeffb25654113aa7785a6e07ec754c70f). Der neuere Checkout enthält nur einen Teil der Dateien. Git bestätigt identische Objekt-IDs für Engine, Controller, Adapter, Profilverzeichnis, Benchmark sowie ADAPTER.md und MODELLE.md. Die beiden Anweisungsdateien wurden berücksichtigt. CLAUDE.md verweist auf AGENTS.md. Der aktuelle Remote-Stand wurde nicht abgefragt.

**Reguläre Meldung.** Laut [Profilbeschreibung](https://github.com/dsactivi-2/voice-hormones/blob/2fdc024330dd0166978805c51029ccc10c5ea449/docs/PROFIL.md) und lokaler Engine gilt je Achse mit Grundwert b, aktuellem Wert x, Abklinganteil d, Änderung Δ und Stärkefaktor f

```text
x_neu = begrenze_auf_0_bis_1(b + (x − b) × (1 − d) + Δ × f)
```

Die erste passende Regel entscheidet. Bei d = 0,30 bleiben pro neutraler Meldung 70 % des bisherigen Abstands zum Grundwert. Der Zeitmaßstab ist die **verarbeitete Meldung**. Ein Sprecherwechsel ohne Tool-Aufruf führt für sich genommen keine Rechnung aus. Ein explizites `neutral` verändert den Zustand. Erzwungene und endgültige Profile folgen Sonderregeln.

**Offline geprüft am 14.12.2026** mit der Paket-CLI aus 0.3.0, Python 3.13.15 auf macOS, ohne Netz oder LiveKit-Sitzung. Die Tabelle zeigt die von der CLI gerundeten Werte. Die Meldungen sind bewusst eingespeist. Sie sagen nichts darüber, wie oft ein Modell im Betrieb tatsächlich meldet.

| Vorgegebene Folge | Beobachtetes Ergebnis |
|---|---|
| `zeitdruck → neutral → neutral`, beide Rollen | Adrenalin 0,65 → 0,52 → 0,42. Profile `tempo → tempo → standard`. Nur beim ersten und letzten Schritt ein Hinweis. |
| `zeitdruck → zeitdruck → neutral → neutral → neutral`, StepSales | 0,65 → 0,96 → 0,74 → 0,57 → 0,46. Die zweite Meldung erzeugt keinen zweiten Tempo-Hinweis, verlängert aber die Wirkung um eine neutrale Meldung. |
| Fünfmal die Gruppe `zeitdruck → neutral → neutral → neutral`, StepSales | Nach vier Gruppen waren acht reguläre Hinweise verbraucht. Beim fünften Zeitdruck blieb das Profil trotz Adrenalin 0,79 auf `standard`. Danach lösten endgültiges Nein und schlechte Nachricht weiterhin Hinweise aus. |
| Endgültiges Nein → Kaufsignal bzw. Zusage → schlechte Nachricht, beide Rollen | `beenden → beenden → anteilnahme`. Die ausdrückliche Ausnahme greift. Das Gespräch bleibt für geschäftliche Angebote geschlossen. |

**Folgerung.** Die Zahl verschickter Hinweise allein kann weder doppelte Updates noch veraltete Zustände sichtbar machen. Besonders prüfenswert ist der Fall, dass der Zeitdruck ausdrücklich endet, das Modell einmal `neutral` meldet und anschließend korrekt schweigt. Der erste neutrale Schritt reicht im Beispiel noch nicht zur Rückkehr. Ob der verbleibende Hinweis dann stört, ist eine Verhaltensfrage für den Prüfplan.

## Umsetzung ohne Eingriff in die Profile

1. **Meldung absichern.** Für synthetische Testläufe eine technische Ereigniskennung außerhalb des freien Tool-Grunds mitführen. Einen doppelten Transport desselben Ereignisses von zwei echten neuen Aussagen trennen. Falls sich Doppelverarbeitung bestätigt, nur bereits erfolgreich verarbeitete Ereignisse unter derselben Kennung unterdrücken. Wiederholungen nach Rücknahme und die vorhandene terminale Notfallzustellung müssen erhalten bleiben. Gleiche Lagen allein sind kein Duplikatschlüssel.
2. **Strategie vor Stil prüfen.** Bei `tempo` zählt zuerst, ob die Person in einem Satz die wesentliche Antwort bekommt. Bei `deeskalation` zählen ein konkreter Bezug zur Beschwerde und das Ausbleiben von Rechtfertigungsdruck. Bei `recruiting_bs` darf Ermutigung keine zusätzliche Zusage erzeugen. Diese Prüfkriterien verändern keine Prompttexte. [Deeskalationsstudie](https://arxiv.org/abs/2606.26106v1) und [CCN](https://arxiv.org/abs/2604.01576v1) liefern dafür überwiegend simulierte Evidenz.
3. **Adapter getrennt prüfen.** Beim Anhängen mehrerer Hinweise auf überholte Anweisungen testen, beim Modell-Turn auf ungewollte Zwischenantworten, beim Ersetzen auf Erhalt von Rolle und Pflichtregeln. Für die STT–LLM–TTS-Kette zusätzlich prüfen, ob ein stilistisch passender Text im Ton hörbar wird. Chat dient als Kontrolle für den Wortlaut. Das sind Prüfziele aus der [Paketdokumentation](https://github.com/dsactivi-2/voice-hormones/blob/2fdc024330dd0166978805c51029ccc10c5ea449/docs/ADAPTER.md). Keine Live-Aussage über SDKs oder Modell-IDs.
4. **Erst nach Diagnose die Dynamik ändern.** Bei nachgewiesenem Pendeln eine niedrigere Austrittsschwelle als die Eintrittsschwelle für genau ein reguläres Profil simulieren. Bei zu langer Bindung an `tempo` stattdessen eine eindeutige Entwarnung oder schnelleres Abklingen der Dringlichkeit untersuchen. Ohne neue Meldung wirkt ein anderer Abklingfaktor ebenfalls nicht. Ausschließlich auf fiktiven Folgen rechnen, Pflicht- und Terminalregeln ausnehmen. Die beiden Fehler haben unterschiedliche Ursachen und verlangen unterschiedliche Tests.

**Grenzen.** Es gibt hier keine Freigabe für veränderte Rollen, Hinweise oder Golden-Daten. `stepsales_de` bleibt identisch zu StepSales v2. Für eine Verhaltensänderung verlangt das Repository eine Owner-Entscheidung und neue Golden-Daten aus StepSales. Andere Profile sind Entwürfe. Der freie Grund wird weder gespeichert noch geloggt. Das Paket, seine Tests und seine Profile blieben unverändert. Es gab keine Telefonate, Live-API-Tests, Bewertung realer Personen oder Rechtsprüfung.

## Einzelbewertungen

Das Jahr bezieht sich auf die arXiv-Erstveröffentlichung, der Link auf die ausgewertete Version. Alle Studienzahlen sind Angaben der jeweiligen Arbeit. Die Konsequenz für das Paket ist meine Ableitung. Die Buchstaben bezeichnen den primären Themenbereich, jede Arbeit ist nur einmal gezählt.

### A · Interner Zustand und Ereignisbewertung (6)

#### A1 · [EmoFSM: A Finite State Machine for Emotional Support Conversation](https://arxiv.org/abs/2504.11837v3)

Yue Zhao et al. · 2025 · arXiv `2504.11837v3` · **Volltext**

EmoFSM zerlegt die Antwort in Lageerkennung, Strategiewahl und Formulierung. Besonders deutlich ist der Beitrag der Strategie zur Textähnlichkeit. Bei der Strategiewahl selbst ist der Vorsprung gegenüber gewöhnlichem überwachten Training unsicher.

- **Methode** — Vier Phasen je Turn. Dasselbe nachtrainierte LLM führt drei Inferenzschritte aus, danach beginnt der Zyklus mit aktualisiertem Verlauf. Kein Funktionsaufruf im untersuchten Sinn.
- **Evidenz und Grenzen** — Abschnitte 2.3 und 2.4, Tab. 5, 7, 14. Auf ESConv fällt ROUGE-L ohne Strategie von 19,22 auf 16,11 und ohne Emotionsschritt auf 19,04. Für Strategie-F1 gegenüber SFT nennt Tab. 14 p = 0,22. Textähnlichkeit misst keinen Telefonerfolg.
- **Für das Paket** — Pro Lage eine beobachtbare Handlung als Prüfkriterium festlegen. Die Trennung ist offline nützlich, drei zusätzliche Modellaufrufe sind für den Sprachpfad unbegründet.

#### A2 · [Care-Conditioned Neuromodulation for Autonomy-Preserving Supportive Dialogue Agents](https://arxiv.org/abs/2604.01576v1)

Shalima Binta Manir, Tim Oates · 2026 · arXiv `2604.01576v1` · **Volltext**

Der gelernte Steuerskalar allein verschlechterte die Autorenmetrik. Erst die Kombination mit einer Auswahl unter mehreren Antworten schnitt besser ab, wobei dieselben Bewertungsmodelle die Auswahl und das Ergebnis beeinflussen.

- **Methode** — Ziele, Grenzen, Dialog und Speicher fließen im Prototyp in ein Signal ein. Pro Turn variiert es Sampling-Parameter für einen von fünf Kandidaten. Vier trainierte Bewerter gewichten unter anderem Druck und Selbstbestimmung.
- **Evidenz und Grenzen** — Tab. 1–3, Abschnitte 8.5 und 8.6, Anhang B. Auf 200 synthetischen Testfällen ergaben sich −0,1498 für das Signal allein, 0,1618 für die Basis und 0,4116 mit Auswahl. Nur ein menschlicher Bewerter für 24 Fälle. Auf zehn echten Gesprächen wurde allein die Basis getestet.
- **Für das Paket** — Druck und Grenzverletzungen separat prüfen. Kein Beleg für biologisch realistische Hormone oder dafür, ein Vulnerabilitätsprofil zu speichern.

#### A3 · [PAIR: Perceptual Affective Inference and Regulation in a Real-Time Multimodal Conversational Agent](https://arxiv.org/abs/2610.07523v1)

Kexin Quan et al. · 2026 · arXiv `2610.07523v1` · **Volltext**

Die Einschätzung, ob ein Ereignis positiv oder negativ erlebt wurde, passte besser zu den Selbstberichten als die geschätzte Aktivierung. Das Gefühl, verstanden zu werden, hing nur schwach mit der Genauigkeit der Zahlen zusammen.

- **Methode** — Textbasierte Ereignisbewertung mit Valenz, Aktivierung, Dominanz, Intensität und Kontrollierbarkeit. Das System wählt eine Strategie, gibt der TTS Sprechparameter vor und schätzt den Zustand nach dem Gespräch erneut.
- **Evidenz und Grenzen** — Abschnitte 3–6, Tab. 1 und 7. 19 Personen, 1.093 Sitzungen über 14 Tage, davon 221 mit gesprochener Eingabe. Anfangskorrelation mit Selbstauskunft für Valenz 0,681, für Aktivierung 0,236. Eine Gruppe, kein isolierter Effekt des Sprachkanals.
- **Für das Paket** — Dringlichkeit aus expliziten zeitlichen Angaben prüfen. Intensität nicht als gemessene Erregung auslegen. Bei Korrekturen überprüfen, ob die nächste Antwort die neue Lage berücksichtigt.

#### A4 · [Controlling Long-Horizon Behavior in Language Model Agents with Explicit State Dynamics](https://arxiv.org/abs/2601.16087v1)

Sukesh Subaharan · 2026 · arXiv `2601.16087v1` · **abstract only**

Ein externer Zustand ermöglicht im Experiment verzögerte Reaktionen und Rückkehr zum Ausgangswert. Mehr Trägheit stabilisiert den Verlauf und verlangsamt zugleich die Reaktion.

- **Methode** — Valenz, Aktivierung und Dominanz (VAD). Ein gedächtnisloser Schätzer liefert den Input für exponentielle Glättung oder eine Regel mit Momentum. Der Zustand fließt ohne Gewichtsanpassung in die Generierung ein.
- **Evidenz und Grenzen** — Festes Protokoll mit 25 Turns und zustandsloser Kontrolle. Kein Wirksamkeitsnachweis für Nutzer oder Sprachadapter. HTML und verwertbare LaTeX-Quelle fehlten, PDF-Konvertierung war serverseitig nicht verfügbar.
- **Für das Paket** — Wechselhäufigkeit und Rückkehrzeit gemeinsam messen. Ein niedriger Wechselzähler allein belohnt ein feststeckendes Profil.

#### A5 · [Sentipolis: Emotion-Aware Agents for Social Simulations](https://arxiv.org/abs/2601.18027v2)

Chiyuan Fu et al. · 2026 · arXiv `2601.18027v2` · **abstract only**

In einer sozialen Simulation verbessert ein mit Gedächtnis gekoppelter Affektzustand die emotionale Kontinuität. Bei kleineren Modellen kann die Glaubwürdigkeit sinken und die Normtreue leidet teilweise.

- **Methode** — Pleasure, Arousal, Dominance (PAD) mit zwei Zeitskalen und Gedächtniskopplung. Genaue Aktualisierung und Promptform bleiben offen.
- **Evidenz und Grenzen** — Mehrere Basismodelle und Bewerter, simulierte soziale Beziehungen. Keine Telefonstudie.
- **Für das Paket** — Unterschiedliches Abklingen für Dringlichkeit und Beziehungswärme nur offline untersuchen. Pflichtregeln getrennt bewerten.

#### A6 · [Modeling Subjectivity in Cognitive Appraisal with Language Models](https://arxiv.org/abs/2503.11381v2)

Yuxiang Zhou et al. · 2025 · arXiv `2503.11381v2` · **abstract only**

Menschen können dieselbe Situation unterschiedlich bewerten. Die Modelle konnten diese Unterschiede durch nachträgliche Kalibrierung nur eingeschränkt abbilden.

- **Methode** — Subjektive Ereignisbewertung als Schätzaufgabe, Vergleich von Prompting und nachtrainierten Modellen. Keine fortlaufende Zustandsmaschine.
- **Evidenz und Grenzen** — Quantitative und qualitative Analysen. Im Abstract fehlen für den Transfer geeignete Fehlerquoten.
- **Für das Paket** — Bei mehrdeutigen Sätzen auch Uneinigkeit zwischen Annotatoren erfassen. Keine demografischen Merkmale für die Zustandsberechnung ableiten.

### B · Meldungen, Tool-Aufrufe und Verlauf (5)

#### B1 · [Reading the Mood Behind Words: Integrating Prosody-Derived Emotional Context into Socially Responsive VR Agents](https://arxiv.org/abs/2603.09324v1)

SangYeop Jeong et al. · 2026 · arXiv `2603.09324v1` · **Volltext**

Bei vorgespielten Äußerungen mit mehrdeutigem Wortlaut bevorzugten die meisten Teilnehmenden den VR-Agenten mit Stimmungshinweis. Das Experiment zeigt, wie nützlich ein passender Hinweis sein kann. Wie gut sich die Stimmung im freien Gespräch erkennen lässt, bleibt offen.

- **Methode** — Pro Äußerung schätzt HuBERT ein Label, das neben der Transkription in den Prompt kommt. Der Versuch kennt die gespielte Zielklasse und prüft deren Wahrscheinlichkeit gegen 0,25. Kein Verlaufsspeicher.
- **Evidenz und Grenzen** — Abschnitte 2–4, Anhänge A, D, E. 28 von 30 bevorzugten die Variante mit Hinweis. Bei gespieltem Ärger lag die Erkennungsrate bei nur 19,3 %. Koreanische Einzelturns, unterschiedliche Empathievorgaben, etwa drei Sekunden Antwortlatenz.
- **Für das Paket** — Bei gleichem Wortlaut die Sprechweise variieren. Keine automatische Zuschreibung von Ärger und keine Übersteuerung eines ausdrücklichen Neins durch Prosodie.

#### B2 · [Multimodal Hidden Markov Models for Persistent Emotional State Tracking](https://arxiv.org/abs/2605.12838v1)

Anamika Ragu, Aneesh Jonelagadda · 2026 · arXiv `2605.12838v1` · **abstract only**

Ein Modell mit Vorliebe für den bisherigen Zustand erzeugte laut Autoren besser interpretierbare emotionale Phasen. In instabilen Abschnitten half zusätzlicher Kontext bei einer Frage-Antwort-Aufgabe.

- **Methode** — Multimodale Valenz und Aktivierung als Beobachtungen für ein Hidden-Markov-Modell mit erhöhter Selbstübergangswahrscheinlichkeit. Phasen ergänzen den LLM-Kontext.
- **Evidenz und Grenzen** — Vergleich mit Gauß-HMM über zeitliche und geometrische Maße sowie Modellurteile. Klinischer Datensatz, kein Nachweis für eine bestimmte Schwelle.
- **Für das Paket** — Häufiges Hin und Her um die Profilgrenze zählen. Eine einfache getrennte Ein- und Austrittsschwelle wäre eine eigene Hypothese.

#### B3 · [When Does an ASR Error Matter? Task-Role Diagnostics for Tool-Using Voice Agents](https://arxiv.org/abs/2610.17619v1)

Xiaolong Wang, Shijie Su, Naqi Xiong · 2026 · arXiv `2610.17619v1` · **abstract only**

Der Einfluss eines Transkriptionsfehlers auf den Tool-Aufruf hängt von der Bedeutung des betroffenen Wortes ab. Zahlen und Verneinungen wirkten sich besonders stark aus.

- **Methode** — Paarweise kontrollierte Änderungen am Eingangstext, danach gemeinsamer Vergleich von Tool und Argumenten. Keine affektive Fortschreibung.
- **Evidenz und Grenzen** — 594 Ausgangsäußerungen. Gemeinsame Trefferrate 82,3 % mit Referenztext und 71,9–74,9 % mit drei Spracherkennungssystemen. Aufgaben sind allgemeiner als Lagemeldungen.
- **Für das Paket** — Verneinung, Endgültigkeit und Zeitbezug in sprachlich nahen Testpaaren prüfen. Wortfehlerrate allein reicht nicht.

#### B4 · [Heard Enough to Act: Early Tool Calling in Spoken Dialogue Systems](https://arxiv.org/abs/2610.34653v2)

Yizhou Peng et al. · 2026 · arXiv `2610.34653v2` · **abstract only**

Ein Sprachmodell kann den Zeitpunkt schätzen, ab dem eine Aktion hinreichend begründet ist. Der berichtete Zeitgewinn bezieht sich nur auf korrekte Aufrufe, die Klassifikationsleistung bleibt begrenzt.

- **Methode** — Markierung des frühesten Zeitpunkts mit ausreichender Information für Tool und Argumente. Trainierte Entscheidung je Audioblock und teilweise Transkription.
- **Evidenz und Grenzen** — 26.694 synthetische Dialoge, 48 Domänen. Makro-F1 für Tool-Zustände 0,48 intern und 0,47 extern. Kein Test irreversibler Profilübergänge.
- **Für das Paket** — Bei Satzkorrekturen den ersten vertretbaren Meldezeitpunkt markieren. Frühe endgültige Übergänge als gesonderten Fehler zählen.

#### B5 · [TOOL-ED: Enhancing Empathetic Response Generation with the Tool Calling Capability of LLM](https://arxiv.org/abs/2412.03096v2)

Huiying Cao et al. · 2024 · arXiv `2412.03096v2` · **abstract only**

Die Arbeit macht externes Alltagswissen über Werkzeuge für empathische Antworten verfügbar. Sie berichtet bessere Antwortgenerierung, prüft aber eine andere Richtung des Informationsflusses als update_hormones.

- **Methode** — Das LLM ruft Wissen ab. Eine persistente Zustandsänderung durch Meldung des LLM ist im Abstract nicht beschrieben.
- **Evidenz und Grenzen** — TOOL-ED auf Basis von EmpatheticDialogues. Der Abstract nennt keine für die Lagemeldung nutzbare Fehlerrate.
- **Für das Paket** — Werkzeugwahl und Argumentrichtigkeit separat prüfen. Diese Studie validiert keine Schreiboperation für einen Affektzustand.

### C · Verhalten, Rolle und Promptsteuerung (3)

#### C1 · [Dynamic Personality Adaptation in Large Language Models via State Machines](https://arxiv.org/abs/2602.22157v1)

Leon Pielage et al. · 2026 · arXiv `2602.22157v1` · **Volltext**

Die Arbeit zeigt an deutschsprachigen Chats, wie eine feste Rolle und wechselnde Verhaltensanweisungen zusammenwirken. Die Schätzung aus kurzen Texten bleibt unsicher. Selbst eine formal korrekte Zahl kann weit vom menschlichen Urteil entfernt liegen.

- **Methode** — Je fünf Zustände für Durchsetzungsvermögen und Wärme. Nach jeder Nachricht mischt der Automat Ausgangslage, aktuellen Zustand, bisherige Verteilung und neuen Einfluss. Die Nutzerseite wählt deterministisch, die Agentenseite zieht einen Zustand. Dessen Text ergänzt die feste Rolle.
- **Evidenz und Grenzen** — Abschnitte 3.3–4, Tab. 1, Anhang H. Drei Fachleute bewerteten 109 deutsche Nachrichten. GPT-4.1 mini mit langem Prompt traf Wärme exakt in 29,36 %, mit einer Stufe Toleranz in 73,39 %. 40 Personen interagierten mit dem virtuellen Patienten. Explorative Studie ohne Nachweis eines Nutzens im Telefonbetrieb.
- **Für das Paket** — Lage und Stärke separat bewerten. Für Stärke zusätzlich den Abstand erfassen. Eine falsche Endentscheidung darf durch Toleranz bei der Stärke nie verschwinden.

#### C2 · [Can Activation Steering Substitute for Prompt-Based Affective Priming in LLM Digital Twins?](https://arxiv.org/abs/2611.22738v1)

Junyi Fan · 2026 · arXiv `2611.22738v1` · **abstract only**

Direkte Aktivierungssteuerung konnte einen Prompt-Effekt nur unter bestimmten Bedingungen nachbilden. Die Wirkung hing von Stärke, Richtung und Zielmetrik ab.

- **Methode** — Vergleich einer Schreibaufgabe mit einem Eingriff in interne Modellaktivierungen. Keine laufende Sprachsteuerung.
- **Evidenz und Grenzen** — 100 simulierte Persönlichkeiten, ein Modell, zwei Themen. Das Weglassen der Schreibaufgabe hatte selbst einen Effekt.
- **Für das Paket** — Nur Methodenvergleich. Für voice-hormones bei Hinweisen bleiben und verschiedene Zielgrößen prüfen.

#### C3 · [AffAdapt: AFFect-driven ADAPTive AI Personas for Seamless Conversations](https://arxiv.org/abs/2608.22702v1)

Nishanth Chidambaram et al. · 2026 · arXiv `2608.22702v1` · **abstract only**

AffAdapt verbindet fortlaufenden Affekt mit der Entscheidung, zuzuhören oder zu sprechen. Unterbrechungen und die Abstimmung der Ausgabekanäle bleiben offene Probleme.

- **Methode** — Streaming-Erkennung, Turn-Management, persistenter Zustand und rollengebundene Ausgabe. Die genaue Updateformel fehlt im Abstract.
- **Evidenz und Grenzen** — Frühe Fallstudie zum Gesprächstraining. Kein isolierter Nachweis für die Zustandskomponente.
- **Für das Paket** — Nach einer Unterbrechung testen, ob ein inzwischen veralteter Hinweis noch die Fortsetzung beeinflusst.

### D · Stimme, Prosodie und Sprachsynthese (3)

#### D1 · [VStyle: A Benchmark for Voice Style Adaptation with Spoken Instructions](https://arxiv.org/abs/2509.09716v2)

Jun Zhan et al. · 2025 · arXiv `2509.09716v2` · **Volltext**

Mehrere gleichzeitige Stimmvorgaben und Stilwechsel innerhalb eines Satzes sind für viele Modelle schwierig. Auch die Sprache beeinflusst die Ergebnisse.

- **Methode** — Pro gesprochenem Auftrag ein explizites oder implizites Stilziel. Ein Audiomodell bewertet zuerst Inhalt, danach Stil und Natürlichkeit. Kein laufendes Update.
- **Evidenz und Grenzen** — Abschnitte 2–3, Tab. 1–2. 1.523 synthetische Anweisungen, sieben Systeme. Spearman-Korrelation des automatischen Urteils mit dem mittleren Menschenurteil 0,7701 für Englisch und 0,7303 für Chinesisch. Gesprochene Aufträge unterscheiden sich von internen Hinweisen.
- **Für das Paket** — Eine vorrangige hörbare Eigenschaft je Hinweis testen. Deutsch und Bosnisch getrennt beurteilen.

#### D2 · [PROEMO: Prompt-Driven Text-to-Speech Synthesis Based on Emotion and Intensity Control](https://arxiv.org/abs/2501.06276v1)

Shaozuo Zhang et al. · 2025 · arXiv `2501.06276v1` · **Volltext**

Die am besten automatisch erkennbare Emotion ergab im untersuchten System nicht die höchste subjektive Bewertung. Auch bei expliziter Steuerung verwechselten Hörer Intensitätsstufen.

- **Methode** — FastSpeech 2 mit trainierten Emotions- und Intensitätsencodern. GPT-4 schlägt begrenzte Anpassungen für Dauer, Energie und Tonhöhe je Satz und Wort vor. Keine Gesprächsdynamik.
- **Evidenz und Grenzen** — Abschnitte 3–5, Tab. 1. Mit beiden Encodern betrug die Klassifikationsgenauigkeit bei lokaler Steuerung 0,797 gegenüber 0,771 bei kombinierter Steuerung. Die subjektiven Mittelwerte lagen umgekehrt bei 3,408 und 3,728. 20 Teilnehmer, Englisch, Intensitätsreferenz modellbasiert.
- **Für das Paket** — Die Stärke der Lagemeldung von der hörbaren Stärke trennen. Für eine TTS-Kette bei identischem Text Verständlichkeit und Natürlichkeit mitprüfen.

#### D3 · [Sympatheia: Emotionally Adaptive Voice Assistant with Continuous Affect Conditioning](https://arxiv.org/abs/2606.00851v1)

Sukru Samet Dindar et al. · 2026 · arXiv `2606.00851v1` · **Volltext**

Bei neutral gesprochenen Fragen profitiert das trainierte System deutlich von einer expliziten Angabe zur Zielstimmung. Bei schon ausdrucksstarker Sprache ist der Unterschied klein. Die Beispiele zeigen auch, wie ein falsches Signal zu unbelegten Gefühlszuschreibungen führen kann.

- **Methode** — Optionales Paar aus Valenz und Aktivierung im Systemprompt, zwölf heuristische Anker. Externe Klassenwahrscheinlichkeiten werden gewichtet gemittelt. LoRA-Training auf synthetischen Sprachpaaren, kein zeitlicher Filter über Turns.
- **Evidenz und Grenzen** — Tab. 1–3, 11–12, 18. Im selben Modell vergab der Audiobewerter mit bzw. ohne Signal bei neutraler Eingabe 4,368 bzw. 1,883 von 5, bei expressiver 4,853 bzw. 4,737. 20 Menschen bewerteten den Systemvergleich, nicht diese Ablation. Der Richter kennt das Ziel.
- **Für das Paket** — Identische Fragen mit unterschiedlichen vorangegangenen Lagen testen. Handlung und stimmliche Umsetzung separat bewerten. Rohwerte im Prompt eines untrainierten Modells sind damit nicht validiert.

### E · Echtzeit, Duplex und Instruktionswechsel (5)

#### E1 · [F-Actor: Controllable Conversational Behaviour in Full-Duplex Models](https://arxiv.org/abs/2601.11329v3)

Maike Züfle et al. · 2026 · arXiv `2601.11329v3` · **Volltext**

Ein eigens trainiertes Duplexmodell befolgte Vorgaben zum Gesprächsstart sehr zuverlässig. Wie oft es kurze Hörersignale gab oder unterbrach, ließ sich deutlich weniger genau steuern.

- **Methode** — Ein Präfix setzt vor dem Gespräch Thema, Beginn und Ereigniszahlen. Ein Sprechervektor kodiert die Stimme. Das nachtrainierte Sprachmodell verarbeitet zwei parallele Audioströme. Keine Aktualisierung des Präfixes während des Gesprächs.
- **Evidenz und Grenzen** — Abschnitte 4–7, Tab. 2 und 5. Für die Variante mit Wortausrichtung, beidseitigem Trainingsziel und zwei Tokens Verzögerung lag der korrekte Start bei 99,8 %. Pearson-r für verlangte und erzeugte Hörersignale betrug 0,54, für Unterbrechungen 0,25. Synthetisches Englisch und Selbstgespräche, fehlerbehaftete Ereigniserkennung.
- **Für das Paket** — Unterbrechen, Zuhörsignale und Überlappung unabhängig vom Inhalt auswerten. Die Zustellung eines neuen Hinweises zur Laufzeit erfordert eigene Tests.

#### E2 · [Instruct-FD: Can Your Full-Duplex Speech System Follow Turn-Taking Instructions?](https://arxiv.org/abs/2607.20460v1)

Yuzhi Tang et al. · 2026 · arXiv `2607.20460v1` · **abstract only**

Explizite Vorgaben zum Sprecherwechsel werden stark unterschiedlich befolgt. Besonders schwierig sind eigenständige Zwischenreaktionen und Unterbrechungen.

- **Methode** — Instruktionsabhängige synthetische Dialoge mit menschlicher Validierung und einem Modellrichter. Mehrturnprüfung ohne eigenen Affektzustand.
- **Evidenz und Grenzen** — Sechs Duplexsysteme, beste berichtete Befolgung 64,4 %. Nicht als erwartete Quote eines Paketadapters verwendbar.
- **Für das Paket** — Erst die nächste tatsächlich mögliche Antwort beurteilen und dazwischenliegende Unterbrechungen kennzeichnen.

#### E3 · [Discourse-Aware Dual-Track Streaming Response for Low-Latency Spoken Dialogue Systems](https://arxiv.org/abs/2602.23266v1)

Siyuan Liu et al. · 2026 · arXiv `2602.23266v1` · **abstract only**

Das Überlappen von Erkennung, Antwortplanung und Synthese verkürzte die berichtete Latenz. Eine frühe kurze Äußerung kann dabei der eigentlichen Antwort vorausgehen.

- **Methode** — Ein kleines Modell erzeugt einen unverbindlichen Einstieg, während ein großes die Antwort plant. Training auf Anschlussfähigkeit, kein Affektzustand.
- **Evidenz und Grenzen** — Zwei Sprachbenchmarks, laut Abstract 19–51 % weniger Latenz. Keine Messung des Zusatzaufwands für update_hormones.
- **Für das Paket** — Zeit bis zum ersten Audio und bis zur ersten inhaltlich passenden Reaktion getrennt ausweisen.

#### E4 · [A Summarized History-based Dialogue System for Amnesia-Free Prompt Updates](https://arxiv.org/abs/2312.13891v1)

Hyejin Hong et al. · 2023 · arXiv `2312.13891v1` · **abstract only**

Die Arbeit behandelt das Beibehalten von Gesprächsinformationen bei Änderungen am Prompt. Das Abstract beschreibt den Entwurf, ohne seine Zuverlässigkeit zu quantifizieren.

- **Methode** — Zusammengefasster Verlauf und ergänzte Informationen für einen Dialogroboter. Wie Aktualisierungen technisch zugestellt werden, bleibt offen.
- **Evidenz und Grenzen** — Architekturhinweis ohne belastbaren Vergleich im Abstract. Kein Nachweis zu LiveKit.
- **Für das Paket** — Nach jedem Hinweis prüfen, ob frühere Sachzusagen erhalten bleiben und überholte Stilvorgaben verschwinden.

#### E5 · [PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models](https://arxiv.org/abs/2602.06053v1)

Rajarshi Roy et al. · 2026 · arXiv `2602.06053v1` · **abstract only**

PersonaPlex kombiniert sprachliche Rollenbeschreibung und Stimmvorgabe für Duplexdialoge. Laut Autoren verbessert es unter anderem Rollentreue und Natürlichkeit im Kundenservice.

- **Methode** — Hybrider Anfangsprompt aus Rollenbeschreibung und Sprachbeispiel. Training auf synthetischen Interaktionen. Kein laufender Wechsel der Instruktionen im Abstract belegt.
- **Evidenz und Grenzen** — Erweiterung eines Duplexbenchmarks auf mehrere Kundenservicerollen. Keine belastbare Aussage über konkrete Paketadapter.
- **Für das Paket** — Bei Profilwechseln dieselbe Stimme und die Aufgabenbefugnisse beibehalten. Rollen- und Stiltreue separat bewerten.

### F · Empathie, Deeskalation und Vertrieb (3)

#### F1 · [Paralinguistic Emotion-Aware Validation Timing Detection in Japanese Empathetic Spoken Dialogue](https://arxiv.org/abs/2603.09307v1)

Zi Haur Pang et al. · 2026 · arXiv `2603.09307v1` · **Volltext**

Ob eine bestätigende Reaktion gerade passt, ist eine eigene Vorhersageaufgabe. Selbst das kombinierte System traf weniger als die Hälfte seiner positiven Vorhersagen richtig.

- **Methode** — Zwei nachtrainierte HuBERT-Encoder verbinden paralinguistische und emotionale Merkmale. An jedem Äußerungsende fällt eine binäre Entscheidung. Keine Antwortgenerierung.
- **Evidenz und Grenzen** — Abschnitt 3.1.2, Tab. 1–5. Japanische Gespräche unter Freunden, 220 Testentscheidungen. Präzision 47,96 %, F1 der positiven Klasse 54,34 %. Der paralinguistische Zweig allein erzielte höhere Präzision bei niedrigerem F1.
- **Für das Paket** — Zusätzlich zur Trefferquote messen, wie häufig der Agent unaufgefordert bestätigt oder dieselbe empathische Geste wiederholt.

#### F2 · [Reducing Conversational Escalation in Large Language Model Dialogue with Nonviolent Communication Constraints](https://arxiv.org/abs/2606.26106v1)

Zhixing Sun, Shenghe Xu, Tao Li · 2026 · arXiv `2606.26106v1` · **Volltext**

Ein Prompt mit Regeln für sachliches Klären und den Verzicht auf Schuldzuweisungen verbesserte den simulierten Konfliktverlauf. Bei starkem Widerstand blieb der mittlere Verlauf in allen drei Systemen negativ.

- **Methode** — Statische Systemanweisung, kein eigener Affektspeicher. Ein zweites Modell reagiert über fünf Runden. Zwei Modellrichter vergleichen Anfang und Ende.
- **Evidenz und Grenzen** — Abschnitt 4, Tab. 1–2 und Anhang D. Bei 500 Szenarien sank die Eskalationsrate für Llama mit starkem Widerstand im ersten Urteil von 64,4 % auf 56,4 %, im zweiten von 75,6 % auf 66,6 %. Keine menschlichen Anrufer. Simulator und Widerstandsstufe wechseln gemeinsam.
- **Für das Paket** — Im Profil deeskalation die erste Reaktion auf Schuldzuweisung, Anerkennung des konkreten Problems und vorschnelle Ratschläge prüfen. Ein Gesprächsabbruch auf Wunsch ist ein Erfolg.

#### F3 · [Towards Personalized Conversational Sales Agents: Contextual User Profiling for Strategic Action](https://arxiv.org/abs/2504.08754v5)

Tongyoung Kim et al. · 2025 · arXiv `2504.08754v5` · **abstract only**

Ein Verkaufsagent mit kontextabhängiger Aktionswahl verbesserte laut Autoren Empfehlungen und Überzeugungserfolg. Der Versuch erlaubt keine Aussage zur Wirkung emotionaler Stimmführung.

- **Methode** — Im Dialog geschätztes Kontextprofil steuert die Auswahl der nächsten Aktion. Ein LLM simuliert Kunden auf Basis von Verhaltensdaten.
- **Evidenz und Grenzen** — E-Commerce-Simulation. Im Abstract fehlt ein Vergleich mit echten Verkaufsgesprächen.
- **Für das Paket** — Nach einer Preisfrage die fachliche Antwort und den zulässigen nächsten Schritt getrennt prüfen. Ein Kaufsignal ersetzt keine Zusage.

### G · Evaluation und simulierte Gesprächspartner (6)

#### G1 · [HumDial-EIBench: A Human-Recorded Multi-Turn Emotional Intelligence Benchmark for Audio Language Models](https://arxiv.org/abs/2604.11594v2)

Shuiyuan Wang et al. · 2026 · arXiv `2604.11594v2` · **Volltext**

Die Rangfolge der Systeme hängt davon ab, ob man den Text oder die Stimme bewertet. Widersprechen sich Wortlaut und Ton, sinkt die Erkennungsgenauigkeit bei allen getesteten Modellen.

- **Methode** — Vorgegebene Gefühlsverläufe und Ursachen über mehrere Sprecherwechsel. Auswahlaufgaben für Verständnis, freie Sprachantwort für Empathie. Kein eigener Zustandsregler.
- **Evidenz und Grenzen** — Tab. 2–5. Acht Modelle, 1.077 Aufgaben auf Chinesisch und Englisch. Bei Qwen2.5-Omni sank die Trefferquote im chinesischen Teil von 88 % auf 22 % bei Konflikt. Zehn Hörer bewerteten das Audio, Modellrichter den Text. Konflikte nur in Einzeläußerungen.
- **Für das Paket** — Zuerst Lagemeldung prüfen, dann den Wortlaut und separat die hörbare Wirkung. Konfliktfälle als eigene Gruppe ausweisen.

#### G2 · [VoxRole: A Comprehensive Benchmark for Evaluating Speech-Based Role-Playing Agents](https://arxiv.org/abs/2509.03940v1)

Weihao Wu et al. · 2025 · arXiv `2509.03940v1` · **abstract only**

Die Arbeit stellt eine umfangreiche Grundlage für die Prüfung von Rollenstabilität über mehrere Sprecherwechsel bereit. Dabei fließen auch Rhythmus und Intonation ein.

- **Methode** — Automatische Verknüpfung von Filmsprache und Drehbüchern, anschließend mehrdimensionale Figurenprofile per LLM. Keine eigene Zustandsaktualisierung.
- **Evidenz und Grenzen** — 13.335 Dialoge aus 261 Filmen. Gespielte Rollen begrenzen die Übertragbarkeit auf Geschäftstelefonie.
- **Für das Paket** — Anrede, Befugnisse und Zusagen vor und nach einem Profilwechsel prüfen.

#### G3 · [AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence](https://arxiv.org/abs/2605.21739v2)

Kate M. Lubrano et al. · 2026 · arXiv `2605.21739v2` · **abstract only**

Die Modellrangfolgen für Gefühlserkennung, Verhaltensklassifikation, Präferenz und Antwortqualität hängen nur schwach zusammen. Präferenz und Qualität unterscheiden Modelle deutlicher als reine Labeltreffer.

- **Methode** — Teilnehmende annotieren pro Turn die eigene Stimmung, das Modellverhalten und die gewünschte Antwort. Diese Selbstberichte stammen von Menschen.
- **Evidenz und Grenzen** — 200 echte Mensch-Modell-Gespräche, elf Modelle. Kein Nachweis für die Korrektheit eines LLM-Selbstberichts.
- **Für das Paket** — Den Wunsch des Gegenübers, etwa Kürze oder Gesprächsende, als eigenes Erfolgskriterium behandeln.

#### G4 · [SpokenUS: A Spoken User Simulator for Task-Oriented Dialogue](https://arxiv.org/abs/2603.16783v2)

Jonggeun Lee et al. · 2026 · arXiv `2603.16783v2` · **abstract only**

Der Simulator verteilt Angaben auf mehrere Turns und entscheidet selbst, wann er spricht. Im berichteten Vergleich fordern die eingefügten Sprachereignisse Sprachagenten zusätzlich heraus.

- **Methode** — Trainierter Simulator mit eigener Sprecherwechselentscheidung. Erweiterungen umfassen verteilte Angaben, Unterbrechungen, Unflüssigkeiten und emotionale Prosodie.
- **Evidenz und Grenzen** — 52.390 Dialoge und 1.034 Stunden im erweiterten Datensatz. Der Abstract nennt bessere menschliche Bewertungen, keine Ergebnisse für Deutsch oder Bosnisch.
- **Für das Paket** — Einwände, Korrekturen und Zustimmungen zeitlich verteilen und mit den gleichen schriftlichen Fällen vergleichen.

#### G5 · [Prompts versus Rules: Auditing and Controlling Speech Naturalness Behaviors in Voice User Simulators](https://arxiv.org/abs/2610.11015v3)

Riqiang Wang et al. · 2026 · arXiv `2610.11015v3` · **abstract only**

Angeforderte Unterbrechungen oder Hörersignale traten im Simulator oft anders auf als geplant. Regelbasiert gesetzte Ereignisse waren im Vergleich besser kontrollierbar.

- **Methode** — Vergleich von Promptsteuerung und regelbasierter Einfügung, gemessen an tatsächlicher Verteilung und Position im Audio. Kein eigener Affektspeicher.
- **Evidenz und Grenzen** — Untersuchung von tau-Voice, einer Promptvariante mit drei Modellen und einem regelbasierten Verfahren. Keine Effektgröße im Abstract.
- **Für das Paket** — Für jeden Test prüfen, ob die geplante Unterbrechung stattgefunden hat. Bei Fehlen Fall als ungültig ausweisen.

#### G6 · [$τ$-Emotion-Bench: Exposing the Interaction Fragility of LLM Agents through Real-World User Emotions](https://arxiv.org/abs/2610.19560v1)

Rishitosh Kumar Singh et al. · 2026 · arXiv `2610.19560v1` · **abstract only**

Gleiche Aufgaben können bei unterschiedlichem Nutzerverhalten verschieden zuverlässig gelingen. Ein hoher mittlerer Erfolg lässt wiederholte Fehlschläge einzelner Verläufe unentdeckt.

- **Methode** — Emotional konditionierte Nutzer verfolgen feste Ziele und dürfen abbrechen. Die Testumgebung erfasst Werkzeugnutzung und Rückfragen über mehrere Schritte.
- **Evidenz und Grenzen** — Zehn Domänen und zwei Nutzersimulatoren. Keine direkten Aussagen zu Audio oder zum Hormonmodell.
- **Für das Paket** — Jeden Fall wiederholt mit gleichbleibendem Ziel prüfen. Gewünschtes Gesprächsende getrennt von frustriertem Abbruch messen.
