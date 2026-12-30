# voice-hormones

Gesprächslage für LiveKit-Voice-Agents: Die Agentin merkt, wenn sich die Lage im Gespräch ändert, und passt ihren Ton an. Wird jemand ungeduldig, fasst sie sich kurz. Nennt jemand einen Todesfall, verkauft sie nicht weiter.

Ein Kern für alle Agenten, ein Adapter je Modell, ein Profil je Agent. Ausgelagert aus StepSales v2 (#360, ADR-0033), dort im Gespräch erprobt; das Verhalten ist 1:1 gleich (Test `test_same_results_as_stepsales_v2`).

## So funktioniert es

1. Das Modell, das die Tools aufruft, meldet mit dem Tool `update_hormones` die Lage, zum Beispiel `gereizt`, und wie stark. Bei GPT-Live ist das das Backend-Modell, bei Gemini und anderen das Modell selbst.
2. Der Code rechnet daraus fünf Werte: `cortisol` (Anspannung), `dopamin` (Nähe zum Ziel), `oxytocin` (Wärme), `adrenalin` (Zeitdruck), `gaba` (Rückzug).
3. Aus den Werten folgt ein Profil, zum Beispiel `deeskalation`. Wechselt das Profil, bekommt die Agentin genau einen kurzen Hinweis, wie sie jetzt sprechen soll.

Erkannt wird nur aus dem Gesagten, nicht aus der Stimme. Der Grund, den das Modell nennt, wird nie gespeichert oder geloggt.

## Einbau in drei Schritten

```bash
uv add "voice-hormones @ git+https://github.com/dsactivi-2/voice-hormones@v0.3.1"
```

```python
from voice_hormones import install

kit = install("recruiting_de", model="openai/gpt-live-1.1", enabled=hormones_on)

agent = MyAgent(instructions=kit.voice_instructions(BASE_PROMPT), tools=[*MY_TOOLS, *kit.tools])
kit.bind(agent)
backend_prompt = kit.backend_instructions(BACKEND_PROMPT)  # nur GPT-Live
```

`install()` wählt den Adapter aus der Modell-ID. Ist `enabled` falsch, ändert das Kit nichts: gleicher Prompt, kein Tool. Die vollständige Anleitung je Modell steht in [`docs/EINBAU.md`](docs/EINBAU.md).

## Modelle und Adapter

| Modell (LiveKit-ID) | Adapter | Wie der Hinweis ankommt |
| --- | --- | --- |
| `openai/gpt-live-1`, `openai/gpt-live-1.1` | `GPTLiveAdapter` | `duplex_session.append_instructions()`, höchstens 500 Tokens |
| `google/gemini-3.8-live` (Alias `gemini-live`) | `TurnAdapter` | `update_instructions(hinweis)`, das Plugin schickt ihn als Modell-Turn |
| `google/gemini-4-live` | `InstructionsAdapter` | `update_instructions(grundprompt + hinweis)`, ersetzt |
| Kette aus STT, LLM und TTS (auch Claude, GPT, Gemini Flash als LLM) | `InstructionsAdapter` | `update_instructions(grundprompt + hinweis)`, ersetzt |
| Text- oder Chat-Agent mit LiveKit | `ChatContextAdapter` (von Hand) | hängt den Hinweis als System-Nachricht an den Verlauf |
| Chatbot ohne LiveKit | `CallbackAdapter(fn)` (von Hand) | übergibt den Hinweis an eine eigene Funktion |
| Hermes-Agent (Nous Research) | Hermes-Plugin `voice-hormones-lage` (Entwurf) | Tool `update_hormones`; Hinweis im Tool-Ergebnis und in jedem Turn über den Hook `pre_llm_call` |

Quellen: LiveKit-Doku „OpenAI GPT-Live“ und „Gemini Live API“ sowie Hermes-Doku „Plugins“ und „Event Hooks“, gelesen am 2026-12-13. Einzelheiten: [`docs/ADAPTER.md`](docs/ADAPTER.md).

Ein Modell „Gemini 3.8 Flash“ gibt es in der LiveKit-Doku nicht; gemeint ist hier `gemini-3.8-live`. Ein Gemini-Flash-Textmodell als LLM in einer Kette läuft über den `InstructionsAdapter`.

## Charakter einstellen (Regler)

Die Grundwerte der fünf Hormone sind die Regler. Ein höherer Grundwert heißt: Die Agentin kippt schneller in das passende Profil. Mehr `oxytocin` macht sie schneller warm, mehr `dopamin` geht früher auf den Abschluss, mehr `cortisol` schaltet schneller auf ruhig.

```python
kit = install("recruiting_de", model=MODEL_ID, enabled=on, baseline={"oxytocin": 0.55})
```

Dauerhaft gehört der Wert ins eigene Profil (`[hormones.oxytocin] baseline = 0.55`). Jede Änderung wirkt wie eine Prompt-Änderung: vorher mit und ohne testen. Werte, die sich nach Datum ändern (etwa ein 28-Tage-Zyklus), sind bewusst nicht eingebaut: Die Agentin wäre je nach Tag anders, Tests wären nicht vergleichbar.

## Eingebaute Profile

| Profil | Rolle | Stand |
| --- | --- | --- |
| `stepsales_de` | Telesales (Verkauf am Telefon) | aus StepSales v2, im Gespräch getestet |
| `recruiting_de` | Recruiting: Bewerberinnen und Bewerber anrufen | Entwurf |
| `recruiting_bs` | Recruiting auf Bosnisch (Übersetzung von `recruiting_de`) | Entwurf |
| `support_de` | Kundensupport | Entwurf |
| `projektmanagement_de` | Projektmanagement: Stand und Blocker mit dem Team | Entwurf |
| `social_media_de` | Social-Media-Management: Inhalte und Freigaben | Entwurf |

Entwurf heißt: Lagen und Hinweise sind Prompting und müssen vom Owner des Agenten geprüft und freigegeben werden. Eigenes Profil anlegen: [`docs/PROFIL.md`](docs/PROFIL.md).

## Kommandozeile

```bash
uv run python -m voice_hormones liste
uv run python -m voice_hormones neu recruiting_de hormones.toml
uv run python -m voice_hormones pruefen hormones.toml
uv run python -m voice_hormones simulieren hormones.toml unsicher zusage:hoch schlechte_nachricht
uv run python -m voice_hormones tabellen hormones.toml
```

## Für Claude und andere Coding-Agents

Drei Skills für Claude Code, Codex und Hermes: Einbau, Profil und Anweisungen. Installation je Agent: [`docs/SKILLS.md`](docs/SKILLS.md). Für Claude Code:

```bash
claude plugin marketplace add dsactivi-2/voice-hormones
claude plugin install voice-hormones@activi-voice-hormones
```

Der Skill [`voice-hormones-einbau`](plugins/voice-hormones/skills/voice-hormones-einbau/SKILL.md) führt Schritt für Schritt durch den Einbau in einen anderen Agenten, auch in einer neuen Sitzung oder einem anderen Konto. Arbeitsregeln für dieses Repo: [`AGENTS.md`](AGENTS.md).

## Grenzen

- Ob das Modul mehr Abschlüsse bringt, ist nicht belegt. Prüfen mit einem Vergleich mit und ohne Modul ([`docs/EINBAU.md`](docs/EINBAU.md), Abschnitt „Testen“).
- Rechtlich offen: ob „auf Ärger reagieren“ als Emotionserkennung nach dem EU AI Act zählt. Vor dem Einsatz mit echten Kunden klären.
- Bei GPT-Live lässt sich ein angehängter Hinweis nicht zurücknehmen; jeder Hinweis sagt deshalb selbst, dass er die früheren ersetzt.

## Entwicklung

```bash
uv sync
uv run pytest
uv run ruff check src tests && uv run ruff format --check src tests
```

## Berater für die Entwicklung

Der gemeinsame Marktplatz enthält voice-hormones-berater 0.5.3. Er berät zu Profilen und Dosierung. In den LiveKit-Worker kommt ausschließlich das Wheel von voice-hormones. Der Berater unter plugins/voice-hormones-berater wird im selben CI-Lauf gegen die Engine geprüft.
