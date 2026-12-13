# Modelle für voice-hormones – Recherche (Stufe 1)

Stand: 2026-12-13. **Entwurf.** Grundlage ist nur die Doku, gemessen ist noch nichts. Der Benchmark (Stufe 2) folgt erst nach Freigabe durch Denis, weil er Inference kostet und API-Schlüssel braucht.

Quellen, gelesen am 2026-12-13 über den LiveKit-Docs-MCP:

- [OpenAI GPT-Live](https://docs.livekit.io/agents/models/realtime/gpt-live.md)
- [Gemini Live API](https://docs.livekit.io/agents/models/realtime/gemini.md)
- [SpaceXAI Grok Voice Agent API](https://docs.livekit.io/agents/models/realtime/spacexai.md)
- [LLM-Übersicht mit LiveKit Inference](https://docs.livekit.io/agents/models/llm.md)
- [Anthropic Claude Plugin](https://docs.livekit.io/agents/models/llm/anthropic.md)
- [OpenRouter Plugin](https://docs.livekit.io/agents/models/llm/openrouter.md)
- Qwen 4: OpenRouter-Modellliste (MCP `list-models`, 2026-12-13)

## Kandidaten

Auswahl von Denis am 2026-12-13. GPT-Live 1 fällt raus, Qwen 4 kommt dazu.

### Runde 1

| Kandidat | Modell-ID | Weg in LiveKit | Adapter | Wie der Hinweis ankommt |
| --- | --- | --- | --- | --- |
| GPT-Live 1.1 + Luna | `openai/gpt-live-1.1`, Backend `gpt-5.6-luna` | Inference (`DuplexModel`) oder Plugin (`GPTLiveModel`) | `GPTLiveAdapter` | `append_instructions`, höchstens 500 Tokens je Aufruf, nur anhängen |
| GPT-Live 1.1 + Terra | dazu Backend `gpt-5.6-terra` | wie oben | `GPTLiveAdapter` | wie oben |
| GPT-Live 1.1 + Sol | dazu Backend `gpt-5.6-sol` | wie oben | `GPTLiveAdapter` | wie oben |
| Gemini 3.8 Live | `google/gemini-3.8-live` (Alias `gemini-live`) | Inference oder Google-Plugin | `TurnAdapter` | Das Plugin schickt neue Anweisungen als Modell-Turn. |

### Runde 2

| Kandidat | Modell-ID | Weg in LiveKit | Adapter | Wie der Hinweis ankommt |
| --- | --- | --- | --- | --- |
| Gemini 4 Live | `google/gemini-4-live` | Inference oder Google-Plugin | `InstructionsAdapter` | `update_instructions` ersetzt (siehe Befund 2) |
| Grok Voice | `xai/grok-voice-3.0` (Inference), Plugin-Standard `grok-voice-latest` | Inference oder SpaceXAI-Plugin | heute `InstructionsAdapter` (Rückfall) | **offen** (siehe Befund 3) |
| Claude in der Kette | Plugin-Standard `claude-sonnet-4-6`; aktuelle ID live prüfen | nur Plugin (`anthropic.LLM`), nicht in Inference | `InstructionsAdapter` | ersetzt |
| Qwen 4 in der Kette | `qwen/qwen4-35b-a3b` (offen) und `qwen/qwen4-max` | nicht in Inference; über das OpenRouter-Plugin (`openai.LLM.with_openrouter`) | `InstructionsAdapter` | ersetzt |

Alle drei GPT-5.6-Backends (Luna, Terra, Sol) gibt es in LiveKit Inference. Bei GPT-Live über Inference muss das Backend ein OpenAI-LLM sein, das Inference anbietet. Luna ist laut Doku das Standard-Backend.

## Befunde aus der Doku

1. **GPT-Live: Das Backend ruft das Tool auf, die Stimme nicht.** Unter `responses`-Delegation entscheidet das Backend-Modell über Tool-Aufrufe. Die Stimme sieht die Tools nicht. Deshalb hängt es vom Backend (Luna, Terra oder Sol) ab, wie gut die Lage erkannt und gemeldet wird. Die Anweisungen beider Modelle lassen sich während der Sitzung nicht ersetzen, nur `append_instructions` anhängen (je 500 Tokens). Das passt zum `GPTLiveAdapter`.
   - `openai/gpt-live-1.1` funktioniert in LiveKit noch nicht als String-Deskriptor, dafür braucht es die Klasse `DuplexModel`. Für `install()` spielt das keine Rolle, weil die Modell-ID dort nur den Adapter auswählt.
2. **Gemini 4 Live über Inference baut bei jedem Hinweis neu auf.** Über LiveKit Inference öffnet jede Änderung der Anweisungen eine neue Verbindung, und Inference spielt das Gespräch neu ein. Über das Google-Plugin ersetzt `update_instructions()` die Anweisungen ohne neue Verbindung. Ein Agent mit Gemini 4 Live und voice-hormones sollte deshalb das Plugin nutzen, oder der Benchmark misst den Neuaufbau mit.
   - Tools sind über Inference `BLOCKING`, über das Plugin standardmäßig `NON_BLOCKING`.
3. **Grok Voice hat keinen eigenen Adapter.** Die Grok Voice Agent API ist laut Doku zur OpenAI Realtime API kompatibel. `adapter_for` wählt für `xai/…` heute den `InstructionsAdapter`. Ob `update_instructions` bei Grok die Anweisungen in der laufenden Sitzung ersetzt, steht nicht in der Doku. Das klärt der Benchmark, bevor Grok als unterstützt gilt.
4. **Claude und Qwen 4 laufen nur über Plugins** (Anthropic bzw. OpenRouter), also mit eigenem API-Schlüssel und eigener Abrechnung, nicht über LiveKit Cloud.
5. **Qwen 4 liefert nur Text.** Beide Qwen-4-Modelle nehmen Text, Bild und Video und geben Text aus. Laut OpenRouter unterstützen beide `tools` und `tool_choice`. Preis bei OpenRouter am 2026-12-13:
   - `qwen4-35b-a3b`: 0,024 $ je 1 Mio. Tokens Eingabe, 0,144 $ Ausgabe
   - `qwen4-max`: 1,425 $ Eingabe, 4,275 $ Ausgabe

   Beide haben Reasoning standardmäßig an. Für Sprache ist das zu langsam und muss im Test aus oder auf `low` stehen.
6. **Neuere OpenAI-Backends.** Inference bietet auch GPT-6 Luna, GPT-6 Sol, GPT-6.1 Terra und andere an. Ob sie als GPT-Live-Backend geprüft werden, entscheidet Denis.

## Benchmark (Stufe 2, Entwurf)

Ziel: Für jeden Kandidaten messen, ob das Modul dort zuverlässig funktioniert.

| Kriterium | Messung |
| --- | --- |
| Tool-Aufruf | Ruft das Modell `update_hormones` bei der passenden Lage auf? Mit der richtigen Lage und Stärke? Ohne Fehlalarm, wenn sich nichts ändert? |
| Befolgen der Hinweise | Ändert sich der Ton nach dem Hinweis wie vorgesehen? Zum Beispiel kürzer bei `zeitdruck`, kein Verkauf mehr bei `anteilnahme`. |
| Weg für Hinweise | Kommt der Hinweis über den Adapter an, ohne Fehler, Neuaufbau oder Unterbrechung? |
| Deutsch und Bosnisch | Je Szenario eine deutsche und eine bosnische Fassung |
| Latenz | Zeit bis zur ersten Antwort, mit und ohne Modul |
| Kosten | Je Gespräch, aus `session.usage` bzw. den Preisen am Testtag |

Aufbau:

- Feste, **fiktive** Szenarien, je Lage mindestens eines, dazu Gegenproben ohne Lagewechsel.
- Ablage unter `benchmark/` im Repo; Ergebnisse mit Datum, Modell-ID und SDK-Version.
- Text-Modelle in der Kette werden im Textmodus getestet. Bei GPT-Live wird wie in StepSales das Backend-Modell im Textmodus getestet, weil GPT-Live nur Audio kann. Die Realtime-Modelle werden mit `lk agent simulate` getestet.

## Offene Fragen an Denis

1. Kommen die neueren Backends (GPT-6 Luna, GPT-6 Sol, GPT-6.1 Terra) mit in den Benchmark?
2. Budget für den Benchmark-Lauf und welche API-Schlüssel: LiveKit Cloud, Anthropic, OpenRouter?
3. Welche bosnischen Szenarien? Prompting bleibt bei Denis.
