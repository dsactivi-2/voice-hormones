# Adapter

Ein Adapter bringt den Hinweis zur Agentin. Er gibt `True` zurück, wenn der Hinweis angekommen ist, und wirft nie: ein Hinweis darf das Gespräch nicht abbrechen. Kommt ein Hinweis nicht an, nimmt der Controller die Meldung zurück und rechnet bei der nächsten neu. Bei `anteilnahme` und `beenden` versucht er es sofort noch einmal und gibt den Hinweis sonst im Tool-Ergebnis mit (`lage_hinweis`).

`install(model=...)` wählt den Adapter mit `adapter_for()`. Von Hand: `install(..., adapter=TurnAdapter())`.

| Adapter | Für | Aufruf | Quelle |
| --- | --- | --- | --- |
| `GPTLiveAdapter` | `gpt-live-1`, `gpt-live-1.1` | `agent.duplex_session.append_instructions(hinweis)` | LiveKit-Doku „OpenAI GPT-Live“, „Session controls“: höchstens 500 Tokens je Aufruf; Anweisungen lassen sich im Gespräch nicht ersetzen |
| `TurnAdapter` | `gemini-3.8-live` und andere Gemini-Modelle außer 4 Live | `await agent.update_instructions(hinweis)` | LiveKit-Doku „Gemini Live API“: auf diesen Modellen schickt das Plugin neue Anweisungen als Modell-Turn |
| `InstructionsAdapter` | `gemini-4-live`, Kette aus STT, LLM und TTS | `await agent.update_instructions(grundprompt + überschrift + hinweis)` | LiveKit-Doku „Gemini Live API“: bei Gemini 4 Live ersetzt `update_instructions()` die Anweisungen |
| `ChatContextAdapter` | Text- und Chat-Agenten mit LiveKit | `agent.chat_ctx.copy()`, System-Nachricht anhängen, `await agent.update_chat_ctx(ctx)` | API in `livekit-agents` 1.9.2 geprüft (`Agent.update_chat_ctx`, `ChatContext.add_message`) |
| `CallbackAdapter(fn)` | Chatbots ohne LiveKit | `fn(agent, hinweis)`, synchron oder `async` | – |
| Hermes-Plugin (`voice_hormones.hermes`) | Hermes-Agenten (Nous Research) | Tool über `ctx.register_tool`; Hinweis im Tool-Ergebnis und je Turn über den Hook `pre_llm_call` (`{"context": ...}`) | Hermes-Doku „Build a Hermes Plugin“, „Event Hooks“: `pre_llm_call` fügt flüchtig in die aktuelle Nutzer-Nachricht ein |
| `AutoAdapter` | wie StepSales v2 | GPT-Live, wenn eine Duplex-Sitzung da ist, sonst `InstructionsAdapter` | – |

Gelesen am 2026-12-13. Ändert LiveKit das Verhalten, hier und in `adapters.py` nachziehen und `GEMINI_REPLACING` prüfen.

## Eigener Adapter

```python
class MeinAdapter:
    async def send(self, agent, hint: str) -> bool:
        try:
            ...  # Hinweis zustellen
        except Exception:
            return False
        return True

kit = install("support_de", model=MODEL_ID, adapter=MeinAdapter())
```

## Nicht geprüft

- Hermes-Plugin in einem laufenden Hermes; geprüft ist nur gegen eine Attrappe von `ctx` (`tests/test_hermes.py`).

- Ob `gemini-3.8-live` einen Hinweis als Modell-Turn zuverlässig befolgt. Vor dem Einsatz im Vergleichstest prüfen.
- Verhalten mit `gemini-3.8-live-extended-thinking`; `adapter_for()` nimmt dort den `TurnAdapter`.
