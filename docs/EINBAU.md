# Einbau in einen Agenten

Stand: 2026-12-14, voice-hormones 0.3.1, getestet mit `livekit-agents` 1.8.13 (StepSales) und 1.9.2 (dieses Repo).

Der Einbau besteht aus sechs Schritten. Für einen Agenten mit GPT-Live sind es etwa 15 Zeilen Code. Bei allem anderen gilt: Das Modul ist standardmäßig aus, und ausgeschaltet ändert es nichts.

## 1. Paket installieren

```bash
uv add "voice-hormones @ git+https://github.com/dsactivi-2/voice-hormones@v0.3.1"
```

Immer eine feste Version (`@v0.3.1`) angeben, nie `main`. Ein Update ist dann eine bewusste Änderung in `pyproject.toml`.

Das Repo ist privat. Lokal reicht eine GitHub-Anmeldung (`gh auth login`). Für den Deploy auf LiveKit Cloud muss der Build das Paket holen können. Zwei Wege:

- **Wheel mitliefern (empfohlen):** im Repo von voice-hormones `uv build` ausführen, die Datei `dist/voice_hormones-0.3.1-py3-none-any.whl` in den Agenten legen (z. B. `vendor/`) und mit `uv add vendor/voice_hormones-0.3.1-py3-none-any.whl` eintragen. Kein Zugriff auf GitHub im Build nötig.
- **Git mit Token:** nur, wenn der Build einen Zugang zu privaten Repos hat. Nicht geprüft.

## 2. Profil wählen

Eingebaute Profile: `stepsales_de` (Telesales), `recruiting_de`, `recruiting_bs` (Bosnisch), `support_de`, `projektmanagement_de`, `social_media_de`.

```bash
uv run python -m voice_hormones liste
```

Passt eines, reicht der Name. Soll es angepasst werden, als eigene Datei kopieren und im Repo des Agenten ablegen:

```bash
uv run python -m voice_hormones neu recruiting_de hormones.toml
uv run python -m voice_hormones pruefen hormones.toml
```

Was man in der Datei ändern kann: [`PROFIL.md`](PROFIL.md). Hinweise und Lagen sind Prompting: Der Owner des Agenten gibt sie frei.

## 3. Schalter festlegen

Das Modul ist je Gespräch an oder aus. Woher der Wert kommt, entscheidet der Agent:

| Quelle | Code |
| --- | --- |
| Dispatch-Metadaten (JSON) | `on, warnings = enabled(meta.get("hormones_enabled"))` |
| Antwort eines Webhooks | `on, warnings = enabled(data.get("hormones_enabled"))` |
| Umgebungsvariable (Test) | `on = env_enabled(os.getenv("HORMONES_ENABLED"))` |

`enabled()` schaltet nur beim Boolean `true` ein; alles andere ist aus und liefert eine Warnung zum Loggen.

## 4. Kit bauen und anschließen

Ein Kit gilt für genau ein Gespräch. In der `entrypoint`-Funktion des Agenten:

```python
from voice_hormones import enabled, install

on, warnings = enabled(metadata.get("hormones_enabled"))
for w in warnings:
    logger.warning(w)

kit = install("recruiting_de", model=MODEL_ID, enabled=on)  # oder "hormones.toml"
```

`MODEL_ID` ist die Modell-ID, mit der der Agent läuft, z. B. `"openai/gpt-live-1.1"`. Daraus wählt `install()` den Adapter.

### GPT-Live 1 und 1.1

GPT-Live hat zwei Prompts: einen für die Stimme (`instructions` des Agenten) und einen für das Backend-Modell (`responses_options["instructions"]`). Das Kit ergänzt beide.

```python
from livekit.agents import Agent, AgentSession, inference

MODEL_ID = "openai/gpt-live-1.1"
kit = install("recruiting_de", model=MODEL_ID, enabled=on)

llm = inference.DuplexModel(
    MODEL_ID,
    voice=VOICE,
    extra_kwargs={"responses_options": {"instructions": kit.backend_instructions(BACKEND_PROMPT)}},
)
agent = Agent(instructions=kit.voice_instructions(VOICE_PROMPT), tools=[*TOOLS, *kit.tools])
kit.bind(agent)
session = AgentSession(llm=llm)
await session.start(agent=agent, room=ctx.room)
```

Mit dem OpenAI-Plugin statt LiveKit Inference: `openai.realtime.GPTLiveModel(model="gpt-live-1.1", responses_options={...})`, sonst gleich.

### Gemini 3.8 Live

Gemini hat nur einen Prompt. `voice_instructions()` enthält deshalb beide Abschnitte, `backend_instructions()` braucht man nicht.

```python
MODEL_ID = "google/gemini-3.8-live"
kit = install("recruiting_de", model=MODEL_ID, enabled=on)

llm = inference.RealtimeModel(model=MODEL_ID, voice=VOICE)
agent = Agent(instructions=kit.voice_instructions(PROMPT), tools=[*TOOLS, *kit.tools])
kit.bind(agent)
```

Bei `gemini-3.8-live` schickt das Plugin neue Anweisungen als Modell-Turn. Der `TurnAdapter` schickt deshalb nur den kurzen Hinweis, nicht jedes Mal den ganzen Prompt. Bei `gemini-4-live` ersetzt `update_instructions()` die Anweisungen; dort nimmt `install()` den `InstructionsAdapter`.

### Kette aus STT, LLM und TTS (auch Claude)

```python
MODEL_ID = LLM_ID  # die ID des LLM, mit der der Agent läuft (nicht GPT-Live, nicht Gemini Live)
kit = install("support_de", model=MODEL_ID, enabled=on)
agent = Agent(instructions=kit.voice_instructions(PROMPT), tools=[*TOOLS, *kit.tools])
kit.bind(agent)
```

Bei unbekannten IDs nimmt `install()` den `InstructionsAdapter`: Grundprompt plus aktueller Hinweis, ersetzt bei jedem Wechsel.

### Text- oder Chat-Agent

Bei Text gibt es keine Stimme; der Hinweis wird an den Verlauf angehängt, der Grundprompt bleibt.

```python
from voice_hormones import ChatContextAdapter, install

kit = install("support_de", model="text", enabled=on, adapter=ChatContextAdapter())
agent = Agent(instructions=kit.voice_instructions(PROMPT), tools=[*TOOLS, *kit.tools])
kit.bind(agent)
```

Ohne LiveKit (eigener Chatbot):

```python
from voice_hormones import CallbackAdapter, install

def add_hint(bot, hint):
    bot.messages.append({"role": "system", "content": hint})

kit = install("support_de", model="text", enabled=on, adapter=CallbackAdapter(add_hint))
kit.bind(bot)
# kit.tools bzw. kit.controller.report(lage, staerke) an das eigene Tool-System anschließen
```

Im Text erkennt das Modell die Lage nur aus den Worten; das ist etwas gröber als am Telefon.

### Hermes-Agent (Nous Research)

Ausführlicher Guide mit Logik und Anpassen an eine gewünschte Persönlichkeit: Skill `voice-hormones-hermes`, Datei `plugins/voice-hormones/skills/voice-hormones-hermes/references/guide.md`.

**Entwurf, in Hermes noch nicht getestet.** Gebaut nach der Hermes-Doku „Build a Hermes Plugin“ und „Event Hooks“ (gelesen am 2026-12-13).

Für einen Hermes-Agenten (z. B. einen Telegram-Bot) gibt es das Hermes-Plugin `integrations/hermes/voice-hormones-lage/`. Den Code liefert `voice_hormones.hermes`; er braucht kein `livekit-agents`.

So wirkt es:

- Das Plugin meldet das Tool `update_hormones` an (`ctx.register_tool`). Das Modell meldet damit die Lage.
- Wechselt das Profil, steht der Hinweis direkt im Tool-Ergebnis (`lage_hinweis`) und wirkt noch im selben Turn.
- Der Hook `pre_llm_call` gibt in jedem Turn die Anleitung zum Melden und den gültigen Hinweis mit. Hermes hängt das flüchtig an die Nutzer-Nachricht an; der System-Prompt des Agenten bleibt unverändert.
- Zustand je Gespräch über `conversation_id`. Der Grund wird nie gespeichert oder geloggt.

Einrichten auf dem Rechner, auf dem Hermes läuft (ab 0.3.1, Plugin bringt den Code selbst mit):

```bash
hermes -p <profil> plugins install dsactivi-2/voice-hormones/integrations/hermes/voice-hormones-lage --no-enable
hermes -p <profil> plugins enable voice-hormones-lage
```

Einstellungen in `~/.hermes/profiles/<profil>/.env`. Das Plugin liest diese Datei selbst, weil Hermes sie im Gateway-Betrieb nicht in die Umgebung des Prozesses lädt (Issue #11):

| Variable | Wert |
| --- | --- |
| `VOICE_HORMONES_ENABLED` | `true` schaltet ein; alles andere: aus, kein Tool, kein Hook |
| `VOICE_HORMONES_PROFILE` | eingebautes Profil (z. B. `recruiting_bs`) oder Pfad zu einer eigenen TOML-Datei |
| `VOICE_HORMONES_SRC` | weglassen; nur zum Testen eines anderen Code-Stands |

Werte aus der Profil-`.env` gehen vor der Umgebung des Prozesses. Danach Hermes neu starten. Ausführlich: Guide `voice-hormones-hermes`, Abschnitt 3.

Grenzen:

- Hermes verwaltet keine Abhängigkeiten direkt aus Git, und das Repo ist privat. Deshalb liefert das Plugin das Paket unter `_vendor/` mit (erzeugt mit `bash scripts/hermes-vendor.sh`, Test prüft Gleichheit mit `src/`).
- `pre_llm_call` läuft einmal je Nutzer-Turn. Innerhalb eines Turns wirkt ein neuer Hinweis nur über das Tool-Ergebnis.
- Der Zustand liegt im Speicher des Hermes-Prozesses (höchstens 500 Gespräche). Nach einem Neustart beginnt jedes Gespräch wieder bei `standard`.
- Ob der Hook `pre_llm_call` die `conversation_id` mitgibt, sagt die Doku nicht sicher. Der Code nimmt sonst die `session_id` und ordnet sie über das Tool dem Gespräch zu.

### Charakter (Grundwerte)

`install(..., baseline={"oxytocin": 0.55})` verschiebt Grundwerte für diesen Agenten. Dauerhaft im eigenen Profil eintragen. Wirkt wie eine Prompt-Änderung: vorher testen.

### Eigene Agent-Klasse

Wer eine eigene Unterklasse von `Agent` hat, übergibt `kit.tools` wie die eigenen Tools und ruft `kit.bind(self)` im Konstruktor oder direkt nach dem Bauen auf. `bind` muss vor dem ersten Tool-Aufruf passieren.

## 5. Tags fürs Auswerten

Am Ende des Gesprächs `kit.session_tags()` zu den eigenen Tags nehmen, z. B. `["hormones:on", "hormone_profile:anteilnahme"]`. Ist das Modul aus, ist die Liste leer. So lassen sich Gespräche mit und ohne Modul vergleichen.

## 6. Testen

1. Ohne Netz: `uv run python -m voice_hormones simulieren <profil> <lage> ...` zeigt, welches Profil wann kommt.
2. Im Agenten: dieselben Szenen zweimal spielen, mit `enabled=False` und `enabled=True`, und die Transkripte vergleichen. Vorlage für Szenen: StepSales `docs/testing/TESTER-HORMON-SKRIPTE.md` (H01 bis H10).
3. Mindestens prüfen: Todesfall oder Unfall (sofort Mitgefühl, kein Verkauf mehr), Ärger (ruhiger statt knapper), Zeitdruck (kurz, Rückruf), Ironie (kein Gesprächsende), schlechte Geschäftszahlen (kein Trauerfall).

## Checkliste

- [ ] Paket mit fester Version eingetragen, Deploy-Weg geklärt (Wheel oder Token)
- [ ] Profil gewählt oder als Datei angelegt und mit `pruefen` geprüft
- [ ] Hinweise und Lagen vom Owner freigegeben
- [ ] Schalter aus einer festen Quelle, Standard aus
- [ ] `install(..., model=MODEL_ID, enabled=on)` je Gespräch
- [ ] Prompts mit `voice_instructions()` und bei GPT-Live `backend_instructions()`
- [ ] `kit.tools` übergeben und `kit.bind(agent)` aufgerufen
- [ ] `kit.session_tags()` am Ende
- [ ] Vergleichstest mit und ohne Modul gelaufen
- [ ] Rechtliche Frage (EU AI Act) für den Einsatz geklärt
