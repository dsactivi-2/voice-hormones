# Suchprotokoll und Lesetiefe

[Zurück zum Bericht](RECHERCHE.md) · 14.12.2026 · Literatur ausschließlich über den aktivierten arXiv MCP Server. Keine Websuche, keine weiteren Literaturdienste, kein Zitationsgraph. Lokale Dateien dienten dem Abgleich des untersuchten Pakets und dem Offline-Test.

## Vor der Recherche ermittelte Werkzeuge

| Zweck | Vom Server angebotene Namen |
|---|---|
| Recherche und Abstracts | `search_papers`, `get_abstract`, `semantic_search`, `citation_graph` |
| Volltexte und lokaler Bestand | `download_paper`, `read_paper`, `list_papers`, `get_paper_outline`, `read_paper_section`, `search_paper_text`, `reindex` |
| LaTeX | `get_paper_latex`, `list_paper_latex_sections`, `get_paper_latex_section` |
| Literaturangaben | `export_citations` |
| Themenbeobachtung | `watch_topic`, `list_watches`, `check_alerts`, `unwatch_topic` |

Genutzt wurden `search_papers` mit vollständigen Abstracts, `download_paper` mit `return_full_text=true` und für die fehlende HTML-Fassung von 2601.16087v1 zusätzlich `list_paper_latex_sections`. Der Server konnte dort weder eine unterstützte Quelldatei öffnen noch das PDF konvertieren. Die vollständigen übrigen Antworten ließen sich direkt im gelieferten Text lesen. Kein weiterer Aufruf zum Nachladen von Seiten war erforderlich. `citation_graph` würde laut Werkzeugbeschreibung Semantic Scholar einbeziehen und wurde ausgelassen.

## Auswahl

- Zeitraum 01.01.2023 bis 14.12.2026, Sortierung nach Relevanz, keine Kategorienbeschränkung. Erste Seite je Anfrage, maximal sechs Treffer bei A1, je vier bei A6, B4–B6, E4–E5 und G3–G5, sonst fünf. Verwandte Suchbegriffe wurden kombiniert. Keine älteren Grundlagenarbeiten aufgenommen. Der optionale Rechtsbereich H ist ausgeklammert.
- 32 unterschiedliche Suchausdrücke, 29 erfolgreiche Abfragen einschließlich leerer Ergebnisse. 113 ausgelieferte Einträge, 108 unterschiedliche IDs vor inhaltlicher Auswahl. Die Grenzen von acht je Thema und 40 insgesamt gelten für die aufgenommenen Arbeiten. Nach Dublettenabgleich und Relevanzprüfung blieben 31 Arbeiten. Das ist eine gezielte Auswahl, keine vollständige systematische Übersicht.
- Vorrang für explizite Update- oder Steuerverfahren, kontrollierte Gegenproben, Sprachdaten und Mehrturnauswertung. Ausgeschlossen wurden unter anderem reine Neurotechnik, fachfremde Anwendungen und Arbeiten ohne erkennbaren Beitrag zur Fragestellung. Die Themenzuordnung folgt dem hauptsächlichen Nutzen. Suchnummer und Kapitelnummer sind unabhängig.
- G1–G3 lieferten HTTP 429. Nach Wartezeit und Umformulierung gelangen G4 und G5. Die Fehlermeldung ist kein Nulltreffer. Die engen Suchen A6 und E1 ergaben null Treffer. Das widerlegt weder hormoninspirierte Verfahren noch dynamische Instruktionswechsel.
- Volltext bedeutet Lektüre des wissenschaftlichen Textes inklusive der vom Server gelieferten inhaltlichen Anhänge. Bibliografien wurden nicht als zusätzliche Quellen ausgewertet. Abbildungen waren nur im Umfang der Textextraktion verfügbar. Keine Anhörung externer Audiodemos oder Reproduktion fremder Experimente. Rein heruntergeladene, nicht vollständig gelesene Arbeiten werden nur anhand des Abstracts zitiert und als **abstract only** gekennzeichnet.
- Titel, Autoren, Jahr und Version stammen aus den MCP-Metadaten. Die Versionsangabe bezeichnet die abgerufene Fassung. Eine gesonderte Kontrolle auf neuere Revisionen oder Peer-Review-Status fand nicht statt.

## Suchausdrücke

Die letzte Spalte nennt die aus der jeweiligen Trefferseite übernommenen IDs, auch bei Mehrfachfund.

| Suche | Ausdruck | Geliefert | Im Bericht |
|---|---|---:|---|
| A1 | `("affective state" OR "emotional state") AND ("dialogue agent" OR "conversational agent" OR "LLM agents")` | 6 | 2603.09324v1, 2601.16087v1 |
| A2 | `("state machine" OR "emotion dynamics") AND emotion AND (dialogue OR conversational)` | 5 | 2504.11837v3 |
| A3 | `("pleasure arousal dominance" OR "PAD model" OR "PAD space") AND (LLM OR dialogue OR agent)` | 1 | 2601.18027v2 |
| A4 | `("appraisal theory" OR "cognitive appraisal") AND (LLM OR "language models")` | 5 | 2503.11381v2 |
| A5 | `("artificial hormone" OR "artificial endocrine" OR neuromodulation OR "hormone-inspired") AND (agent OR LLM)` | 5 | 2604.01576v1 |
| A6 | `("artificial hormones" OR "artificial hormone system" OR "artificial endocrine system") AND (agent OR robot)` | 0 | – |
| B1 | `("self-reported" OR "self-report" OR "tool calling" OR "function calling") AND ("emotional state" OR "emotion tracking") AND LLM` | 1 | – |
| B2 | `("dialogue state tracking" OR "emotion tracking" OR "emotion shift") AND emotion AND dialogue` | 5 | 2604.11594v2, 2605.12838v1 |
| B3 | `("speech emotion" OR "user emotion" OR "emotion tracking") AND ("spoken dialogue" OR "spoken conversation")` | 5 | 2606.00851v1 |
| B4 | `("tool use" OR "function calling" OR "tool calling") AND ("voice agents" OR "spoken dialogue" OR "speech agents")` | 4 | 2610.17619v1, 2610.34653v2 |
| B5 | `("self-reported emotions" OR "emotion self-report" OR "self-reported emotion" OR "emotion self-reporting") AND (LLM OR chatbot OR dialogue)` | 3 | 2610.07523v1 |
| B6 | `("function calling" OR "tool calling") AND (emotion OR "affective state" OR "emotional state") AND (agent OR dialogue)` | 4 | 2610.19560v1, 2412.03096v2 |
| C1 | `("emotion-conditioned" OR "emotion-controllable" OR "emotional response generation") AND dialogue` | 5 | 2606.00851v1 |
| C2 | `("persona consistency" OR "persona-consistent") AND (emotion OR emotional)` | 5 | 2509.03940v1, 2608.22702v1 |
| C3 | `("prompting" OR "prompt steering") AND "emotion control" AND LLM` | 5 | 2501.06276v1 |
| C4 | `"activation steering" AND (emotion OR affective)` | 5 | 2611.22738v1 |
| D1 | `("expressive TTS" OR "expressive speech synthesis") AND ("emotion control" OR "emotion intensity")` | 2 | – |
| D2 | `("speech-to-speech" OR "spoken language model") AND ("instruction following" OR "instruction-following") AND (emotion OR prosody)` | 5 | 2509.09716v2 |
| D3 | `("prosody control" OR "prosodic control") AND ("speech language" OR LLM OR dialogue)` | 4 | – |
| E1 | `("real-time" OR realtime) AND ("system prompt" OR "dynamic instructions") AND ("speech" OR "spoken dialogue")` | 0 | – |
| E2 | `"full-duplex" AND ("instruction following" OR "instruction-following" OR "system prompt") AND (spoken OR speech)` | 5 | 2601.11329v3, 2607.20460v1 |
| E3 | `latency AND ("voice agents" OR "spoken dialogue systems") AND (pipeline OR streaming)` | 5 | 2602.23266v1 |
| E4 | `("prompt updates" OR "instruction updates" OR "dynamic prompting" OR "runtime instructions") AND (speech OR dialogue OR "voice agent")` | 4 | 2312.13891v1 |
| E5 | `("system prompts" OR "system prompt" OR "dynamic instructions") AND ("speech-to-speech" OR "voice agents" OR "full-duplex")` | 1 | 2602.06053v1 |
| F1 | `("empathetic spoken dialogue" OR "empathetic speech" OR "empathetic spoken")` | 5 | 2603.09307v1 |
| F2 | `("de-escalation" OR deescalation) AND (dialogue OR conversational OR "customer service")` | 5 | 2606.26106v1, 2602.22157v1 |
| F3 | `(sales OR "customer service") AND (persuasion OR empathy) AND (dialogue OR conversational)` | 5 | 2504.08754v5 |
| G1 | `"emotional intelligence" AND benchmark AND (LLM OR "large language models")` | HTTP 429 | – |
| G2 | `("user simulation" OR "user simulator") AND ("voice agents" OR "spoken dialogue" OR "speech agents")` | HTTP 429 | – |
| G3 | `ti:"voice" AND ("user simulator" OR "user simulation" OR "simulated users") AND (benchmark OR evaluation)` | HTTP 429 | – |
| G4 | `ti:"emotional intelligence" AND (benchmark OR evaluation) AND LLM` | 4 | 2605.21739v2 |
| G5 | `("user simulation" OR "simulated users") AND (speech OR "voice agent") AND evaluation` | 4 | 2603.16783v2, 2610.11015v3 |

## Kontrolle der zwölf Volltexte

Jeweils ab Zeichen 0, ungekürzt laut Server. Die Zeichenzahl dient der Vollständigkeitsprüfung der Übertragung, nicht als Qualitätsmaß.

| Arbeit | Version | Quelle | Empfangene Zeichen | Abgeschnitten |
|---|---|---|---:|---|
| EmoFSM: A Finite State Machine for Emotional Support Conversation | [2504.11837v3](https://arxiv.org/abs/2504.11837v3) | html | 52369 | nein |
| Care-Conditioned Neuromodulation for Autonomy-Preserving Supportive Dialogue Agents | [2604.01576v1](https://arxiv.org/abs/2604.01576v1) | html | 45425 | nein |
| PAIR: Perceptual Affective Inference and Regulation in a Real-Time Multimodal Conversational Agent | [2610.07523v1](https://arxiv.org/abs/2610.07523v1) | html | 45063 | nein |
| Reading the Mood Behind Words: Integrating Prosody-Derived Emotional Context into Socially Responsive VR Agents | [2603.09324v1](https://arxiv.org/abs/2603.09324v1) | html | 40895 | nein |
| Dynamic Personality Adaptation in Large Language Models via State Machines | [2602.22157v1](https://arxiv.org/abs/2602.22157v1) | html | 77420 | nein |
| VStyle: A Benchmark for Voice Style Adaptation with Spoken Instructions | [2509.09716v2](https://arxiv.org/abs/2509.09716v2) | html | 23122 | nein |
| PROEMO: Prompt-Driven Text-to-Speech Synthesis Based on Emotion and Intensity Control | [2501.06276v1](https://arxiv.org/abs/2501.06276v1) | html | 29341 | nein |
| Sympatheia: Emotionally Adaptive Voice Assistant with Continuous Affect Conditioning | [2606.00851v1](https://arxiv.org/abs/2606.00851v1) | html | 115400 | nein |
| F-Actor: Controllable Conversational Behaviour in Full-Duplex Models | [2601.11329v3](https://arxiv.org/abs/2601.11329v3) | html | 69871 | nein |
| Paralinguistic Emotion-Aware Validation Timing Detection in Japanese Empathetic Spoken Dialogue | [2603.09307v1](https://arxiv.org/abs/2603.09307v1) | html | 27581 | nein |
| Reducing Conversational Escalation in Large Language Model Dialogue with Nonviolent Communication Constraints | [2606.26106v1](https://arxiv.org/abs/2606.26106v1) | html | 32492 | nein |
| HumDial-EIBench: A Human-Recorded Multi-Turn Emotional Intelligence Benchmark for Audio Language Models | [2604.11594v2](https://arxiv.org/abs/2604.11594v2) | html | 28947 | nein |
