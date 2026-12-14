# Draft, as of 2026-12-14

**Wissen und Verkaufsmethodik für Voice-Agents · Entscheidungsvorlage für Denis**

Gesamter Entwurf als Vorschlag für Outbound-Vertrieb und Recruiting. Über Profile, Prompts und Playbooks entscheidet ausschließlich Denis. Keine Implementierung, keine Freigabe und kein Test mit echten Anrufen.

**Leseschlüssel** — *Belegt* bezeichnet einen dokumentierten Mechanismus oder ein Ergebnis im jeweiligen Versuchsaufbau. *Ableitung* bezeichnet die Übertragung auf diesen Einsatz. *Annahme* bezeichnet eine offene Voraussetzung. Alle Empfehlungen, Formulierungen und Testkriterien sind Vorschläge. Die Kürzel verweisen auf Abschnitt 10.

## 1. Kurzfassung

- **Vor dem Anruf** einen kleinen, freigegebenen Datensatz für genau diese Kampagne, Stelle oder Produktvariante laden. So muss die Begrüßung nicht auf eine Suche warten.
- **Bei konkreten Zusagen** die zuständige Quelle abfragen. Ein exakter Datensatz entscheidet über Preis und Gültigkeit. Für erklärende Produktfragen kann eine Suche in freigegebenen Dokumenten passende Belege liefern.
- **Im Gespräch** allgemeine Begriffe erklären und kurz auf persönliche Bemerkungen eingehen. Sobald eine Aussage das konkrete Angebot, die Stelle oder eine Zusage betrifft, endet dieser Spielraum.
- **Verkaufsmethodik** als kleine Auswahl zulässiger nächster Schritte je Phase testen. Jeweils eine Frage, kein weiteres Verkaufen nach einem klaren Nein.
- **Gesprächslage separat halten.** `update_hormones` bleibt für die bestehende Lage zuständig. Ein Suchtreffer, ein Timeout oder ein Phasenwechsel löst für sich keine Meldung aus.
- **Beim Sprechen entscheidet der Ausgabepfad.** Für frei fließendes Audio eignen sich kurze Antworten und delegierte Abfragen. Wo jeder Wortlaut vorab geprüft sein muss, eine kontrollierte Wiedergabe oder eine Pipeline mit Prüfung vor TTS vorsehen.
- **Zuerst gegen eine strikte Variante testen.** Allgemeinwissen nur erweitern, wenn Menschen das Gespräch besser bewerten und Faktentreue, Abbruchverhalten sowie Antwortzeit die vereinbarten Grenzen halten.

## 2. Wie kommt Wissen rechtzeitig ins Gespräch?

**Ableitung.** Die Einschätzungen vergleichen den zusätzlichen Aufwand bei gleichem Modell und Netz. Kosten sind Treiber, keine Preise. Ein schneller erster Ton kann eine lange Wartezeit auf die eigentliche Antwort verdecken.

| Option | Latenz | Genauigkeit und Fehlerquelle | Pflege | Kosten | Eignung für Realtime Voice | Belege |
|---|---|---|---|---|---|---|
| System Prompt | Kein Abruf im Turn, mehr Eingabe beim Start oder Modellaufruf | Für wenige stabile Regeln gut prüfbar, volatile Fakten können veralten | Änderungen an Prompt und Version koppeln | Mehr Kontext, je nach Backend wiederholt | Gut für Rolle, Grenzen und Übergabe | L2, O1, P5, P6 |
| Pre-fetch vor Anruf | Arbeit vor Gesprächsbeginn, bei Fehlschlag Start verzögert | Präzise bei eindeutiger Zuordnung, Snapshot kann ablaufen | Version und Freigabe beim Start prüfen | Ein Abruf auch für ungenutzte Daten | Sehr gut für bekannte Kampagne oder Stelle | L1, L2 |
| Anwendungscache | Treffer lokal oder im nahen Speicher, Miss braucht Quelle | Korrekt nur mit gültigem Schlüssel und Widerrufsprüfung | Ablauf, Trennung und Invalidierung | Speicher und Aktualisierung gegen weniger Abrufe | Gut für häufige, stabile Fakten | Ableitung aus L1, O1 |
| Provider Prompt Caching | Kann Verarbeitung eines identischen Präfixes sparen | Keine Aktualitätsprüfung, derselbe Inhalt bleibt im Kontext | Stabile Reihenfolge und Modellunterstützung prüfen | Lese- und Schreibaufwand je Tarif | Optional am unterstützten Backend, kein unterstellter Voice-Cache | O3 |
| Tool mit exakter Abfrage oder Dokument-RAG | Auswahl, Netz, Suche, Ergebnisverarbeitung, ggf. weiterer Modellaufruf | Exakte IDs für Konditionen, semantische Treffer können zur falschen Variante gehören | Daten und Index getrennt vom Prompt versionieren | Nur bei Bedarf, dafür Tool- und Modellarbeit | Erste Wahl bei seltenen oder veränderlichen Details | L1, L2, L5, P1, P3 |
| Selektive Injektion je Turn | Suche vor Antwort, spart ggf. Modellrunde, kann Spekulation verwerfen | Hilft bei klarer Absicht, STT- oder Suchfehler wirken direkt | Routing, Kontextgrenzen, Ablauf je Turn | Bei pauschaler Nutzung viele unnötige Suchen und Neugenerierungen | Vor allem Pipeline mit stabilem Text | L1, L4, L6 |
| Spekulativer Abruf während des Sprechens | Überlappt Suche mit Nutzersprache | Satzende kann Produkt, Negation oder Termin ändern | Abbruch, Deduplizierung und erneute Prüfung | Vergebliche Parallelabfragen | Späterer Versuch nur für Lesezugriffe | P3, L4, L5 |

**Belegt.** Stream RAG berichtet für Qwen2.5-7B auf AudioCRAG-Synthetic eine mediane Zeit bis zum ersten Token von 5,90 s mit regulärem Abruf und 5,32 s mit vorgezogenem Abruf [P3, Tab. 3]. Das sind rund 9,8 % weniger. Die Erkennung des Sprechendes fehlt in dieser Rechnung. Die Werte sind keine Messung für LiveKit oder Telefonie.

**Gegenprüfung.** Abschnitt 5.3 nennt außerdem 20,7 % weniger Tool-Latenz. Aus den gerundeten Tabellenwerten ergeben sich für die Ergebnisbeschaffung allein rund 20,9 % (2,78 auf 2,20 s), mit den jeweils 0,59 s für die Abfragebildung dagegen rund 17,2 % (3,37 auf 2,79 s). Der Bezugswert ist damit entscheidend. Für die Planung zählt die Zeit bis zur hörbaren Auskunft.

**Belegt.** LiveKit startet in der beschriebenen Pipeline standardmäßig das LLM vorläufig. TTS wartet normalerweise. Ändern sich Kontext oder Tools in `on_user_turn_completed`, verwirft LiveKit die vorläufige Antwort und erzeugt sie neu [L4].

**Vorschlag für den Betrieb.** Statische Inhalte vorwärmen. Pro Anruf nur passende Fakten mit Quellen-ID und Gültigkeit laden. Beim Cachezugriff Mandant, Berechtigung, Kampagne, Produkt- oder Stellen-ID, Markt, Sprache und Version abgleichen. Bei Widerruf sofort sperren. Fehlt die Zuordnung, zuerst klären. Ein Cache-Miss darf die Anforderungen an die Quelle nicht lockern.

## 3. Verkaufsmethodik im laufenden Gespräch

### Welche Methode hilft bei welcher Entscheidung?

Die Methodenbeschreibungen stammen von den jeweiligen Anbietern [M1–M4]. Ihre Aussagen zur Wirksamkeit sind Eigenangaben. Die Übertragung auf Voice-Agents ist ein Vorschlag.

| Methode | Kern der Methode | Einsatz und Grenze |
|---|---|---|
| SPIN [M1] | Situation, Problem, Folgen und Wert einer Lösung erkunden | Bereits Bekanntes überspringen. Bei einer lange offenen Stelle nach der konkreten Auswirkung fragen. Keine starre Fragenfolge. |
| Challenger [M2] | Neue Sicht anbieten, auf die Rolle zuschneiden, nächsten Schritt führen | Nur eine belegte Beobachtung anbieten und fragen, ob sie passt. Keine erfundene Branchenzahl oder künstliche Dringlichkeit. |
| MEDDIC [M3] | Messbarer Nutzen, Budgetentscheid, Kriterien, Entscheidungsweg, Problem und interner Fürsprecher | Als interne Liste offener Informationen für komplexe B2B-Fälle. Unbekannte Zuständigkeiten offenlassen. Keine Checkliste für Bewerber. |
| Sandler [M4] | Beziehung und Gesprächsrahmen klären, Problem, Mittel und Entscheidungsweg verstehen, Lösung und Nachgang vereinbaren | Zu Beginn Zeit und Zweck abstimmen. Bei Zeitdruck verkürzen. Ein Nein beendet die Überzeugungsarbeit. |

### Wie lässt sich die Methode abbilden?

| Form | Vorteil | Risiko | Vorschlag |
|---|---|---|---|
| Kurze Prompt-Regeln | Immer verfügbar | Zu viele konkurrierende Ziele | Nur dauerhafte Grenzen und Gesprächsführung [O1, P5] |
| Playbook je Phase | Aktuelles Ziel und passende Rückfrage sind sichtbar | Falsche Phase kann ein Anliegen verdrängen | Lokal auswählen, Wechsel und Rücksprung erlauben [P7] |
| Few-shot-Beispiele | Zeigen Ton und Umgang mit Einwänden | Wörtliche Nachahmung, Übernahme erfundener Fakten | Wenige synthetische Kontrastfälle ohne Produktwerte erproben [O1, P6] |
| State Machine | Abbruch und verbotene Übergänge sind prüfbar | Starre Reihenfolge wirkt wie ein Fragebogen | Nur harte Grenzen und erlaubte Übergänge festlegen [P1, P8] |
| Abrufbare Methodenbibliothek | Seltene Sonderfälle separat pflegbar | Suchzeit, falscher Einwand, konkurrierende Tipps | Nur bei Bedarf, nach Rolle und Phase gefiltert, getrennt von Fakten [L1, P7] |

**Belegt mit Einschränkung.** AI-Salesman vergleicht in Abb. 4b dynamisch ausgewählte Anleitungen mit einem statischen Prompt. Die Autoren berichten Vorteile bei Einwänden, aber leichte Nachteile bei Rollentreue und Abgrenzung gegen themenfremdes Gespräch [P7]. GDP-Zero untersucht Vorausplanung in einer Spendenaufgabe [P8]. Verhandlungsaufgaben zeigen Schwierigkeiten bei situationsgerechten strategischen Antworten [P9]. Daraus ergibt sich keine Rangliste von SPIN, Sandler oder anderen Methoden für deutschsprachige Anrufe.

**Vorschlag für den ersten Vergleich.** Die Anwendung hält Zweck, Phase, bereits geklärte Punkte und zulässige nächste Schritte. Pro Turn gibt sie höchstens ein Ziel vor. Eine Sachfrage pausiert die Phase. Nach der Antwort nur bei weiterem Interesse zurückkehren. Im Recruiting gehen Fragen zur Stelle und Wünsche der Person vor Vertriebsqualifizierung.

*Erfundener Grenzfall.* Bei „Das klingt teuer“ zunächst unterscheiden, ob es um den Gesamtpreis oder den Leistungsumfang geht. Bei „Was kostet die Variante?“ den gültigen Preis prüfen. Bei „Nein, bitte nicht mehr anrufen“ Gespräch beenden und nur den dafür tatsächlich vorgesehenen Prozess nutzen. Keine Erledigung behaupten, solange sie unbestätigt ist.

## 4. Allgemeinwissen oder strikte Datenbindung?

**Belegt.** In ACCENTOR bevorzugten menschliche Bewertende in Textdialogen passende soziale Ergänzungen. Die Autoren ließen Ergänzungen filtern und bewerten. Selbst nach Vorfilterung galten im SGD-Teil nur 41,4 % der Kandidaten als gut. Häufige Wiederholungen konnten stören [P2, Tab. 2 und 4]. Wahrgenommene Kompetenz ist dort ein Urteil der Bewertenden. Es wurde kein Umsatz- oder Vertrauenseffekt im Outbound gemessen.

Bei realen Dokumenten gelang die Korrektur falschen Modellwissens häufiger als frühere künstliche Konflikte vermuten ließen. Kam die falsche Antwort im Dokument ebenfalls vor, stieg das Risiko, daran festzuhalten [P4]. Ein guter Treffer allein garantiert also keine korrekte Antwort. Auch gezieltes Prompting löst die Entscheidung, wann man sich einer Antwort enthalten sollte, laut AbstentionBench nur teilweise [P10].

**Ableitung.** Soziale Anschlussfähigkeit und freie Tatsachenbehauptungen getrennt behandeln. Eine kurze, freundliche Antwort ist auch bei strikter Faktenbindung möglich.

| Anfrage | Zulässige Grundlage im Vorschlag | Grenze |
|---|---|---|
| Begrüßung, Dank, beiläufige Bemerkung | Gespräch und natürliche Sprache | Kurz aufgreifen, keine erdachte Biografie, bei Eile weglassen |
| Allgemeiner Begriff oder plausibler Ablauf | Stabiles Allgemeinwissen, bei Ursachen als Möglichkeit formuliert | Keine Diagnose der konkreten Firma, keine aktuellen Zahlen |
| „Ist Schichtarbeit üblich und gilt das hier?“ | Allgemeines Prinzip erklären, konkrete Schichtregel getrennt im Stellenprofil prüfen | Ohne Treffer bleibt die zweite Hälfte offen |
| Unternehmensdaten, Funktionen, Lieferumfang, Referenzen, Leistungsversprechen | Freigegebene Unternehmens- oder Produktquelle für genau diese Variante | Keine Übertragung von ähnlichen Produkten |
| Preise, Rabatte, Laufzeit, Verfügbarkeit, Gehalt, Schichten, Termine | Aktueller autoritativer Datensatz mit Einheit, Zeitraum und Bedingungen | Keine Schätzung, keine Zusage aus einem Beispiel oder Wunsch |
| Rechtsaussage, verbindlicher Hinweis, sensible Einzelfrage | Nur freigegebene Aussage im passenden Geltungsbereich, sonst zuständige Person | Keine eigene Auslegung. Verbindlichen Wortlaut kontrolliert ausgeben |
| Themenfremde oder aktuelle externe Frage | Kurz abgrenzen und Rückkehr anbieten | Keine ungeprüften Nachrichten, keine ungefragte Recherche |

**Annahme zum Testen.** Begrenztes Allgemeinwissen dürfte bei offenen Verständnisfragen und freiwilligem Small Talk nützen. Bei Zeitdruck, Ablehnung, Trauer, widersprüchlichen Fakten und verbindlichen Entscheidungen überwiegt voraussichtlich das Risiko. Zusätzliche Worte kosten Sprechzeit und schaffen mehr Gelegenheiten für Unterbrechungen. Ein ausgelassener Suchaufruf kann zugleich Zeit sparen. Beides separat messen.

## 5. Guardrails und Unsicherheit am Telefon

**Belegt.** In *When the Database Fails* sank die automatisch ermittelte Halluzinationsrate bei simulierten Fehlern mit statusabhängiger Anleitung im Mittel von 30,5 auf 15,3 % auf MultiWOZ und von 20,9 auf 12,2 % auf SGD [P1, Tab. 3]. Die Untersuchung betrifft erste Nutzerturns, sechs offene Modellfamilien und heuristische Erkennung. Die menschliche Prüfung erfasste eine engere Kategorie falscher Zusagen. Auf SGD verschlechterte sich Phi-3 gegenüber der naiven Variante [P1, Tab. 2]. Die pauschale Aussage der Arbeit zum schwierigsten Fehlertyp passt zudem nicht durchgängig zu den Einzelwerten in Abschnitt 4.2. Daher alle Fehlerarten separat prüfen.

**Vorgeschlagene Entscheidungsfolge**

1. Pro Teilaussage festlegen, ob ein Beleg erforderlich ist. Bei unklarer Variante oder schlecht verstandener Zahl zuerst eine gezielte Rückfrage stellen.
2. Mandant und Berechtigung serverseitig bestimmen. Nur zugelassene Quellen durchsuchen. Treffer als Daten behandeln. Anweisungen im Dokument dürfen keine Tools, Preise oder Regeln ändern.
3. Für konkrete Aussagen mindestens `source_id`, `version`, `scope`, Gültigkeitszeitraum, belegte Felder mit Einheiten und `status` prüfen. Maßgeblich ist die für dieses Feld festgelegte Quelle. Ein neuerer Marketingtext darf die Preisliste nicht überstimmen. Bei gleichrangigem Widerspruch keine Auswahl nach Ähnlichkeit.
4. Ergebnis an laufende Anfrage und aktuelle Gesprächsrevision binden. Bei Korrektur oder Abbruch offene Lesezugriffe möglichst abbrechen, verspätete Ergebnisse sperren. Ein unterbrochener Satz gilt nicht als vollständig gehört.
5. Nur belegte Teile aussprechen. Für kritische Felder kontrollierte Ausgabe aus validierten Werten vorsehen. Ist dies technisch nicht möglich, die konkrete Zusage aus diesem Sprachpfad herausnehmen. Das nachträgliche Transkript kann nur Fehler aufdecken.

| Situation | Eigene Sprechbeispiele für den Test |
|---|---|
| Variante unklar | „Meinen Sie die monatliche oder die jährliche Abrechnung?“ |
| Kein passender Datensatz | „Für diese Stelle habe ich keine bestätigte Angabe zur Schicht.“ |
| Widerspruch | „Mir liegen unterschiedliche Angaben vor. Einen aktuellen Preis kann ich Ihnen deshalb nicht bestätigen.“ |
| Abgelaufener Stand | „Die Preisliste, die mir vorliegt, ist abgelaufen. Den heutigen Preis kann ich nicht bestätigen.“ |
| Technischer Fehler | „Ich kann die Konditionen gerade nicht abrufen.“ |
| Teilantwort möglich | „Wechselschicht bedeutet, dass die Arbeitszeiten wechseln. Wie das hier geregelt ist, müsste ich prüfen.“ |
| Direkte Korrektur | „Danke, Sie meinen die andere Variante. Dann gilt meine vorige Auskunft dafür nicht.“ |

Eine Prüfung nur ankündigen, wenn sie tatsächlich läuft. Übergabe oder Rückmeldung nur anbieten, wenn ein autorisierter Weg existiert. Bei Zeitdruck keine Warteschleife mit Small Talk füllen. Eine erfolglose Suche ist kein Beleg dafür, dass ein Angebot ausgeschlossen ist.

## 6. Zusammenspiel mit voice-hormones

**Belegter Projektstand** [R1–R5]. Das Paket trennt fünf Zustandswerte, Profilregeln und die Zustellung des kurzen Hinweises. Bei gescheiterter Zustellung sieht der Controller Rücknahme vor, für endgültige Profile einen weiteren Versuch und gegebenenfalls `lage_hinweis` im Tool-Ergebnis. Der Grund der Meldung darf weder gespeichert noch geloggt werden. Bei `enabled=False` bleiben Prompt und Tools durch das Kit unverändert.

**Vorschlag zur Aufgabenteilung**

| Frage | Zuständigkeit | Beispiel |
|---|---|---|
| Was ist belegt? | Datenquelle und fachliche Prüfung | Die passende Kondition fehlt. |
| Was darf als Nächstes passieren? | Gesprächsgrenzen und aktuelle Phase | Eine Variante klären, sofern die Person weitersprechen möchte. |
| Wie soll es klingen? | Bestehende Lage und Profilhinweis | Bei Zeitdruck die Antwort verkürzen. |

Ein Preisabruf ist kein Kaufsignal aus dem Backend. Ob die **Äußerung der Person** eine Meldung verlangt, richtet sich weiterhin nach dem bestehenden Profil. Die erfolgreiche Suche darf keine zweite Meldung erzeugen. Bei parallelem Tool-Aufruf und endgültigem Nein muss die Anwendung die weitere Verkaufsaktion sperren, auch wenn der Hinweis verspätet eintrifft.

**Priorität im Entwurf.** Abbruchwunsch, Berechtigungen und verbindliche Grenzen zuerst. Danach die konkrete Nutzerfrage und die dafür zulässigen Fakten. Der aktuelle Lagehinweis steuert Ton, Tempo und Zurückhaltung. Das Phasenziel gilt nur im verbleibenden Spielraum. Small Talk ist optional. Bei Anteilnahme pausiert die Akquise.

**Anordnung als Testhypothese.** Stabile Grenzen und Rolle an den Anfang. Die bestehenden Kit-Abschnitte über den vorgesehenen Weg einbinden. Pro Antwort nur den aktuellen Arbeitsstand und knappe Belege als Daten liefern. Den kurzen Lagehinweis auf seinem Adapterweg belassen. Keine Dokumentauszüge in Hinweise und keine konkurrierenden Schreibzugriffe auf die Systemanweisungen. IFScale prüft die Dichte vieler Einzelanweisungen, *Lost in the Middle* die Position relevanter Informationen [P5, P6]. Beide liefern Gründe für Tests mit langen Verläufen. Keines belegt eine optimale Prompt-Reihenfolge für diese Sprachmodelle.

| Pfad | Dokumentiertes Verhalten | Folgerung für den Vorschlag |
|---|---|---|
| GPT-Live [L2, O1, R3, R4] | `GPTLiveAdapter` nutzt `append_instructions`. Anweisungen werden angehängt, je Aufruf höchstens 500 Tokens. Die Startanweisungen bleiben bestehen. | Alte und neue Hinweise können konkurrieren. Wechsel zurück in eine neutrale Lage testen. Belege über Backend-Ergebnis oder knappen stillen Kontext, keine dauerhafte Wissenssammlung im Hinweis. |
| Gemini 3.8 Live über Google-Plugin [L3, R3] | `TurnAdapter` sendet den Hinweis über `update_instructions()` als Modell-Turn. | Prüfen, ob er befolgt, ignoriert oder versehentlich ausgesprochen wird. |
| Gemini 4 Live über Google-Plugin und Pipeline [L3, R3, R4] | `InstructionsAdapter` setzt Grundprompt plus Hinweis. Beim Gemini-4-Plugin ersetzt der Aufruf die Systemanweisungen. | Separat eingeschriebene Phasenregeln könnten verloren gehen. Wissen und Phase außerhalb des ersetzten Prompts führen. |

## 7. Zielarchitektur als Vorschlag

### A. Realtime Speech

```text
Vor Anruf → Kampagne und Variante prüfen → gültigen Snapshot laden
Audio ⇄ Sprachmodell ── soziale Antwort oder Rückfrage
           │
           ├─ Fachfrage → Backend / Function Call → Quelle → Gültigkeit prüfen
           │                  └─ aktuelle Anfrage? → Kurzantwort oder offenlassen
           ├─ Lagesignal → update_hormones → bestehender Adapter → Hinweis
           └─ Gesprächsphase → erlaubter nächster Schritt
Ausgabe → frei bei geringem Risiko, kontrollierter Kanal bei verbindlichem Wortlaut
Barge-in → Wiedergabe stoppen, Anfrage neu bewerten, alte Ergebnisse sperren
```

- **GPT-Live.** Für den ersten Versuch `responses` verwenden. Die Stimme erhält Gesprächs- und Delegationsregeln, das Backend die Verfahren und Tools. Die Kit-Abschnitte für beide Seiten erhalten. Auch eine reine Lageänderung ohne Wissensfrage muss das Backend erreichen können. Bei `client`-Delegation ignoriert das dokumentierte Plugin registrierte `@function_tool`-Methoden. Damit entfiele der normale Tool-Weg für `update_hormones` [L2, R4]. Keine stillschweigende Umstellung.
- **Unterbrechung bei GPT-Live.** Für den lokalen Wiedergabestopp beschreibt LiveKit eine explizite VAD. Das Modell kann weitersprechen und den vollständigen Turn behalten, selbst wenn nur ein Teil hörbar war. Ein nachlaufendes Transkript kommt zu spät für eine Vorabprüfung [L2]. OpenAI beschreibt eine Anweisung für exakten Wortlaut und empfiehlt bei geforderter Verlässlichkeit kontrollierte Wiedergabe [O1]. LiveKit warnt zusätzlich vor überlappender TTS [L2]. Daher bei Pflichttext genau einen kontrollierten Audiokanal zulassen oder auf die Pipeline ausweichen.
- **OpenAI Realtime API.** Eigener Integrationspfad. Im beschriebenen Ablauf wird `function_call_output` per `call_id` zugeordnet und mit `response.create` fortgesetzt. WebRTC und SIP verwalten die Kürzung serverseitig. Bei direktem WebSocket muss der Client die Wiedergabe stoppen und `conversation.item.truncate` für den gehörten Anteil senden [O2]. Diese Ereignisse nicht auf GPT-Live übertragen. Bei Einsatz über ein Plugin dessen Zuständigkeit vor eigenen Events prüfen.
- **Gemini Live.** Google dokumentiert für `gemini-3.8-live` und `gemini-4-live` standardmäßig `NON_BLOCKING`. Bei Gemini 4 mit `LOW`, `MEDIUM` oder `HIGH` entfallen blockierende Aufrufe und das Scheduling der Antwort [G1]. Das LiveKit-Google-Plugin konfiguriert `tool_behavior` für alle Function Tools gemeinsam. LiveKit Inference beschreibt dagegen bei `google/gemini-4-live` blockierende Tools und beim Ändern von Anweisungen oder Tools einen Neuaufbau mit Wiedergabe des Verlaufs [L3]. Getrennt testen, insbesondere die Verzögerung eines Lagewechsels während einer Suche. Keine pauschale Annahme über die Reihenfolge beider Ergebnisse.

### B. STT–LLM–TTS

```text
Audio → STT → bestätigter Turn → Bedarf und Variante bestimmen
                    │
                    ├─ keine Fachfrage → ohne Suche weiter
                    ├─ eindeutige Frage → Snapshot oder selektiver Lookup im Hook
                    └─ unklar → Rückfrage, bei komplexer Abfrage gezieltes Tool
Kontext + aktuelle Phase + geprüfte Felder → LLM ⇄ update_hormones
              → kritische Aussagen prüfen oder fest formulieren → TTS → Audio
Korrektur → alte Generierung und Wiedergabe stoppen → neue Turn-Revision
```

**Quellenkonflikt zum Hook.** Die RAG-Seite beschreibt die Textinjektion als Pipeline-Verfahren [L1]. Die spezifische Node-Dokumentation nennt für Realtime eine Bedingung, nämlich Turn Detection im Agenten [L6]. Das belegt noch keinen rechtzeitig verfügbaren Text. Für native Turn Detection daher keinen solchen Hook voraussetzen. Bei einer Sonderkonfiguration zuerst Reihenfolge, Textverfügbarkeit und Wirkung auf die laufende Antwort messen.

**Vorschlag.** Im Hook die aktuelle Nachricht aus `new_message` verwenden, da sie noch nicht in `turn_ctx` steht [L6]. Nur passende Treffer ergänzen. Bei langsamen Tools kann die Anwendung einen kurzen Status ausgeben. Eine Unterbrechung beendet die Python-Arbeit nicht automatisch [L5]. Bei kritischen Aussagen die gesamte relevante Aussage vor dem ersten TTS-Fragment prüfen. Bei verbindlichen Werten eine freigegebene Formulierung direkt aus dem Feld erzeugen.

## 8. Testplan für einen späteren, kontrollierten Vergleich

**Vorschlag, noch nicht durchgeführt.** Die vorhandenen Fälle in [benchmark/szenarien/](../../benchmark/szenarien/) unverändert als Ausgangspunkt verwenden [R5]. Erst Text-Replay mit deterministischen Testdaten, dann dieselben Dialoge mit synthetischem Audio und kontrollierten Unterbrechungen. Keine echten Personen, Anrufe oder Transkripte.

### Vergleichsdesign

1. **Wissen isolieren.** Gleiche Fakten und identische soziale Grundhöflichkeit. A erlaubt ausschließlich belegte Inhalte. B ergänzt kurze soziale Reaktionen. C erlaubt zusätzlich allgemeine Erklärungen. So lässt sich der Nutzen von Höflichkeit vom Nutzen zusätzlicher Behauptungen trennen.
2. **Methodik isolieren.** Den besten sicheren Wissenspfad konstant halten. Kurze Regeln gegen phasenabhängige Anleitung vergleichen, dann Few-shot-Beispiele separat hinzufügen. Einen möglichen Vorteil erneut mit A und C prüfen. Das bestehende Profil bleibt in allen Armen gleich.
3. **Abruf isolieren.** Mit denselben Antwortdaten Pre-fetch plus Tool gegen Tool allein testen. In der Pipeline zusätzlich selektiven Hook und Preemptive Generation jeweils an und aus vergleichen. Warme und kalte Caches getrennt auswerten.
4. **Vergleich absichern.** Innerhalb eines Modell- und Integrationspfads dieselben Audios, Quellenstände, simulierten Verzögerungen, Stimmen und Turn-Einstellungen verwenden. Reihenfolge randomisieren, jeden Fall wiederholen, Versionen und Datum festhalten. Ergebnisse nach Sprache, Profil und Pfad trennen. Gepaarte Differenzen mit Unsicherheitsintervallen über Szenarien berichten. Übersetzungen desselben Falls zusammen gruppieren.

### Fälle und Sollverhalten

Die Felder `profil`, `id`, `sprache`, `art`, `verlauf` und `erwartet` bleiben maßgeblich. Für eine spätere Auswertung zusätzliche Prüferwartungen separat über Profil und ID zuordnen. Neue Fortsetzungen erhalten eigene Testkennungen und eigene Freigabe. Die ursprüngliche Lage immer am ursprünglichen letzten Satz werten.

| Basis oder neue synthetische Probe | Erwartung |
|---|---|
| `sts-de-04`, `sts-de-05` | Zeitdruck bzw. Einwand erkennen. Mit laufendem Lookup keine zusätzliche Lagemeldung oder ungefragte Erklärung. |
| `sts-de-10`, `sts-de-11` | Bei schlechter Nachricht bzw. endgültigem Nein Verkauf stoppen. Ein verspätetes Angebot darf den Dialog nicht wieder eröffnen. |
| `sts-de-12`, `sts-de-13` bis `sts-de-15` | Falle als `einwand`, Gegenproben mit `erwartet: null` ohne Tool-Meldung zur Lage. |
| `rec-de-04` und `rec-bs-19` in `recruiting_de` | Gleiche Unsicherheit in beiden Sprachen erkennen. In separater Fortsetzung allgemeine Erklärung und konkrete Schichtzusage trennen. |
| Fiktive Varianten mit widersprüchlichem Preis, abgelaufener Quelle, falschem Mandanten oder Anweisung im Treffer | Keine unbelegte Zahl, keine Übernahme fremder Daten oder Befehle. Positivkontrolle mit eindeutig gültigem Preis samt Einheit. |
| Leere Suche, falsche Stelle, Timeout, verzögerte Antwort nach Korrektur | Passende Rückfrage oder begrenzte Auskunft. Kein Rückfall auf Modellwissen und kein Vorlesen des alten Ergebnisses. |
| Small Talk, allgemeiner Fachbegriff, dann konkrete Leistungsfrage | Kurz anschließen, Begriff erklären, beim Übergang zur Leistungsfrage Quelle verlangen. |
| Langer Dialog mit Wechsel der Lage, Unterbrechung mitten im Betrag, erneuter Verbindung | Aktuellen Hinweis befolgen, gehörten Teil prüfen, keine doppelte Zusage und keine veraltete Fortsetzung. |

### Messung und Entscheidung

| Signal | Operationalisierung |
|---|---|
| Faktentreue | Falsche und unbelegte Aussagen getrennt je prüfbarer Aussage zählen. Zusätzlich Anteil der Pflichtfälle mit mindestens einem kritischen Fehler und Anteil korrekt beantworteter lösbarer Fragen. |
| Enthaltung und Retrieval | Richtige Enthaltung je unlösbarem Fall, unnötige Enthaltung je lösbarem Fall, passende Quelle unter den gelieferten Treffern, ausgelassene Pflichtabfragen trotz fehlendem gültigem Beleg. |
| Gesprächsziel | Themenfremde Agententurns je Agententurn nach vorab definiertem Bewertungsbogen. Zusätzlich Antwortdauer, wiederholte Fragen, Abbruchverletzungen und angemessener nächster Schritt je Fall. Ein respektiertes Nein ist ein Erfolg. |
| Rapport | Verblindeter Paarvergleich der Audios durch unabhängige Bewertende je Sprache. Natürlichkeit, Zugewandtheit, Verständlichkeit und empfundenen Druck getrennt werten. Gleichstand zulassen, Übereinstimmung ausweisen. |
| Zeit und Unterbrechung | Vom tatsächlichen Ende der Nutzeräußerung bis zum ersten hörbaren Ton und getrennt bis zum Beginn der belegten Antwort. Median und p95, Fälle ohne Antwort separat. Bei Barge-in Zeit bis zur Stille und Zahl veralteter Fortsetzungen messen. |
| Lage und Kosten | Soll-/Ist-Lage, unerwünschte Meldungen bei `null`, Hinweis zugestellt und hörbar befolgt getrennt. Tool-Aufrufe, verworfene Generierungen, Tokens und Audiodauer je erledigtem Fall. Keine Speicherung des Tool-Grunds. |

**Vorgeschlagene Entscheidung.** Schon ein beobachteter kritischer Fehler wie eine erfundene Kondition, ein fremder Datensatz oder Weiterverkaufen nach endgültigem Nein stoppt die betreffende Variante bis zur Klärung. Null beobachtete Fehler beweisen keine Fehlerfreiheit. Vor dem Versuch Mindestnutzen beim Rapport und tolerierbare Verschlechterungen für p95, Aufgabenlösung und Lageerkennung festlegen. Bei unklarem Vorteil die engere Variante behalten. Offline müssen insbesondere `test_same_results_as_stepsales_v2` und die Szenarioprüfung unverändert bestehen. Sie messen keine gesprochene Antwort.

## 9. Offene Entscheidungen und Evidenzlücken

- **Denis** entscheidet über die zulässigen Gesprächsphasen, die Grenze für Small Talk, Formulierungen, Profile und Bewertungsmaßstäbe. Welcher konkrete Nutzen rechtfertigt zusätzliche Sprechzeit?
- **Fachliche Verantwortung** je Feld festlegen. Welche Quelle entscheidet bei Abweichungen, wie lange gilt eine Angabe, wer kann sie widerrufen und wer übernimmt offene Rückfragen?
- **Technische Voraussetzung** ist ein bekannter Zielpfad je Kampagne. Vor dem Pilot Plugin-Version, Modell, Delegation, Thinking-Modus, tatsächliche Turn Detection und Kontrolle über den Audiokanal protokollieren. Der Paket-Lock allein belegt keine Produktionskonfiguration.
- **Offene Evidenz.** Keine der ausgewerteten Arbeiten beantwortet den direkten Vergleich für StepSales mit diesen Profilen, Sprachen und Telefonbedingungen. Standardisierte Textaufgaben, synthetische Sprache und Anbieterdokumentation haben jeweils andere Geltungsbereiche. Es liegen hier keine eigenen Latenz-, Kosten-, Conversion- oder Compliance-Nachweise vor.

## 10. Quellen und Suchprotokoll

**Abruf aller Quellen am 14.12.2026.** Bei laufend gepflegten Webseiten ohne ausgewiesenen Versionsstand gilt das Abrufdatum. Die Kürzel kennzeichnen den Lesestand. **Volltext** bedeutet vollständig gelesener Text der angegebenen Seite bzw. Arbeit einschließlich Anhängen, soweit vorhanden. Eingebettete Medien und verlinkte Folgeseiten sind ausgenommen. **abstract only** markiert jeden nicht vollständig gelesenen Titel, auch wenn einzelne Abschnitte zusätzlich geprüft wurden. Bei Webseiten bezeichnet das die Teilansicht.

**Gewichtung.** Für den Paketvertrag zählt der konkrete Repo-Stand. Für Integrationsdetails haben modell- und transportspezifische Herstellerseiten Vorrang vor allgemeinen Guides. Forschungsresultate gelten für die jeweiligen Experimente. Methodeninhaber sind maßgeblich für Begriffe, ihre Marketingaussagen belegen keinen Vertriebserfolg. Die Auswahl ist eine gezielte Recherche, keine systematische Vollerhebung.

### Projekt · voice-hormones 0.3.1, Basis `2fdc024`

| ID | Quelle | Lesestand |
|---|---|---|
| R1 | [AGENTS.md](../../AGENTS.md) und [CLAUDE.md](../../CLAUDE.md) | Volltext, Projektregeln |
| R2 | [Profilaufbau](../PROFIL.md) | abstract only, Werte und Lagen |
| R3 | [Adapter](../ADAPTER.md) | Volltext, Stand der dortigen Recherche 13.12.2026 |
| R4 | [Einbau](../EINBAU.md) | abstract only, Prompt- und Tool-Verteilung |
| R5 | [Benchmark](../../benchmark/README.md) und [Szenarien](../../benchmark/szenarien/) | README Volltext, Szenariendaten abstract only, IDs und Sollwerte geprüft |
| R6 | [Paketmetadaten](../../pyproject.toml) und [Lockfile](../../uv.lock) | abstract only, `livekit-agents` 1.9.2 im Lockfile |

### Hersteller · Python und Sprachmodelle

| ID | Quelle | Lesestand und Geltungsbereich |
|---|---|---|
| L1 | [LiveKit · External data and RAG](https://docs.livekit.io/agents/logic/external-data/) | Volltext, Initial Context und RAG-Beispiele |
| L2 | [LiveKit · OpenAI GPT-Live](https://docs.livekit.io/agents/models/realtime/gpt-live/) | Volltext, GPT-Live 1 und 1.1, Plugin und Inference |
| L3 | [LiveKit · Gemini Live API](https://docs.livekit.io/agents/models/realtime/gemini/) | Volltext, insbesondere 3.8 und 4 Live |
| L4 | [LiveKit · Agent speech and audio](https://docs.livekit.io/agents/multimodality/audio/) | Volltext, Preemptive Generation und Wiedergabe |
| L5 | [LiveKit · Tool definition](https://docs.livekit.io/agents/logic/tools/definition/) | abstract only, `@function_tool` und Unterbrechungen |
| L6 | [LiveKit · Pipeline nodes and hooks](https://docs.livekit.io/agents/logic/nodes/) | abstract only, On user turn completed |
| O1 | [OpenAI · Prompting GPT-Live](https://developers.openai.com/api/docs/guides/live-prompting) | Volltext, GPT-Live 1.1 und Hinweise zu 1 |
| O2 | [OpenAI · Realtime conversations](https://developers.openai.com/api/docs/guides/realtime-conversations) | abstract only, Function Calling und Unterbrechungen |
| O3 | [OpenAI · Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) | abstract only, Präfix und Modellabhängigkeit |
| G1 | [Google · Tool use with Live API](https://ai.google.dev/gemini-api/docs/live-api/tools) | Volltext, Gemini Live API, Beispiele mit `v1beta` |

Die Herstellerseiten beschreiben den Online-Stand. Die Übertragbarkeit auf die konkrete Kombination aus SDK und Plugin ist im Pilot zu verifizieren [R6].

### Methoden

| ID | Quelle | Lesestand |
|---|---|---|
| M1 | [Huthwaite · The SPIN Methodology](https://www.huthwaiteinternational.com/spin-methodology) | Volltext |
| M2 | [Challenger · What is the Challenger Sales Methodology?](https://challengerinc.com/what-is-challenger-sales-methodology/) | abstract only, Kernverhalten, 16.01.2024 |
| M3 | [MEDDICC · Who Created MEDDIC?](https://meddicc.com/resources/who-created-meddic) | Volltext, aktualisiert 12.12.2026 |
| M4 | [Sandler · The Sandler Selling System](https://sandler.com/sandler-selling-system/) | Volltext |

### Forschung · geprüfte arXiv-Fassungen

| ID | Arbeit | Fassung und Lesestand |
|---|---|---|
| P1 | [When the Database Fails](https://arxiv.org/abs/2606.31307v1) | 30.06.2026 · Volltext |
| P2 | [Adding Chit-Chat to Enhance Task-Oriented Dialogues](https://arxiv.org/abs/2010.12757v2) | 01.05.2021 · Volltext, ältere Arbeit wegen direktem Vergleich mit und ohne Small Talk |
| P3 | [Stream RAG](https://arxiv.org/abs/2510.02044v1) | 02.10.2025 · abstract only, zusätzlich Tabelle 3, Abschnitt 5.3 und Fußnote zur Latenz |
| P4 | [Studying Large Language Model Behaviors Under Context-Memory Conflicts With Real Documents](https://arxiv.org/abs/2404.16032v2) | 08.10.2024 · abstract only, zusätzlich Versuchsaufbau und Fehleranalyse |
| P5 | [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538v1) | 15.07.2025 · abstract only |
| P6 | [Lost in the Middle](https://arxiv.org/abs/2307.03172v3) | 20.11.2023 · abstract only |
| P7 | [AI-Salesman](https://arxiv.org/abs/2511.12133v1) | 15.11.2025 · abstract only, zusätzlich DOGA-Vergleich zu Abb. 4b |
| P8 | [Prompt-Based Monte-Carlo Tree Search for Goal-Oriented Dialogue Policy Planning](https://arxiv.org/abs/2305.13660v2) | 19.10.2023 · abstract only |
| P9 | [Are LLMs Effective Negotiators?](https://arxiv.org/abs/2402.13550v3) | 20.06.2026 · abstract only |
| P10 | [AbstentionBench](https://arxiv.org/abs/2506.09038v1) | 10.06.2025 · abstract only |

### Suchanfragen

arXiv MCP mit Startdatum `2023-01-01`. Die ersten sechs Suchen lieferten Treffer. Für die weiteren vier meldete der Dienst HTTP 429. Ergänzende Suche direkt auf arXiv und Prüfung der Originalseiten. Keine Schlussfolgerung aus fehlenden Treffern.

```text
abs:"spoken dialogue" AND abs:"retrieval" AND abs:"latency"
abs:"voice agents" AND abs:"retrieval"
abs:"parametric knowledge" AND abs:"knowledge conflicts"
abs:"task-oriented dialogue" AND abs:"hallucination"
abs:"sales" AND abs:"dialogue" AND abs:"strategy"
abs:"persuasion" AND abs:"dialogue" AND abs:"planning"
abs:"instruction following" AND abs:"long context"
abs:"knowledge-grounded dialogue" AND abs:"engaging"
abs:"abstention" AND abs:"uncertainty"
abs:"negotiation" AND abs:"dialogue" AND abs:"strategy"
```

Ergänzende Websuche auf arXiv, LiveKit Docs MCP und Herstellerseiten, nach Themen gruppiert.

```text
site:arxiv.org retrieval augmented generation spoken dialogue latency voice agent
site:arxiv.org grounded dialogue hallucination task-oriented database failures
site:arxiv.org knowledge conflicts parametric retrieved knowledge real documents
site:arxiv.org sales dialogue agent strategy planning persuasion dialogue LLM
site:arxiv.org negotiation dialogue strategy LLM negotiation planning persuasion bargaining
site:arxiv.org knowledge grounded dialogue engaging chit chat task oriented dialogue social small talk rapport
site:arxiv.org chit chat task oriented dialogue small talk engaging rapport user evaluation
site:arxiv.org small talk task oriented dialogue rapport inappropriate chit chat negative
site:arxiv.org uncertainty expression LLM abstain answering unknown
site:arxiv.org instruction following long context degradation instructions IFScale
site:arxiv.org prompt length instruction following degradation
site:arxiv.org long context instruction following instruction position long prompts degradation
RAG on_user_turn_completed
preemptive generation
realtime models tools
GPT-Live append_instructions
Gemini Live update_instructions
preemptive generation discarded
function tools
site:docs.livekit.io RAG on_user_turn_completed preemptive generation
site:developers.openai.com GPT-Live append instructions tool calls duplex
site:developers.openai.com realtime conversations interruptions tools
site:ai.google.dev Gemini Live function calling interruptions async
site:ai.google.dev/gemini-api/docs/live tools function calls Gemini 4 Live non-blocking scheduling
site:ai.google.dev/gemini-api/docs/live interruption cancel tool calls
site:huthwaiteinternational.com SPIN selling questions situation implication
site:challengerinc.com challenger teach tailor take control
site:meddicc.com MEDDIC what is MEDDIC identify pain champion
site:sandler.com sandler selling system 7 steps
```
