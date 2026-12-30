---
name: voice-hormones-einbau
description: Baut das Paket voice-hormones (Gesprächslage, „Hormone“) in einen LiveKit-Voice-Agenten ein, mit Profil, Adapter je Modell (GPT-Live, Gemini Live, STT-LLM-TTS) und Schalter. Verwenden, wenn ein Agent Hormone, Emotionen oder Gesprächslage bekommen soll.
---

# voice-hormones in einen Agenten einbauen

Das Paket `voice-hormones` (Repo `dsactivi-2/voice-hormones`, privat) gibt einem LiveKit-Voice-Agenten eine Gesprächslage: Das Modell meldet mit dem Tool `update_hormones` die Lage, der Code rechnet fünf Werte und schickt bei einem Profilwechsel einen kurzen Hinweis an die Agentin. Ausgelagert aus StepSales v2 (#360).

Verwandte Skills: `voice-hormones-profil` (Profil einrichten und konfigurieren) und `voice-hormones-anweisungen` (Hinweise, Lagen und Prompts schreiben).

Ausführliche Anleitung im Paket-Repo: `docs/EINBAU.md`, Profil-Format: `docs/PROFIL.md`, Adapter: `docs/ADAPTER.md`. Ist das Repo erreichbar, diese Dateien zuerst lesen; sie gehen diesem Skill vor.

## Regeln

- **Nicht raten:** Modell-ID, LiveKit-Version und Prompt-Aufbau des Agenten aus seinem Code lesen. SDK-Verhalten live in der LiveKit-Doku prüfen (Docs-MCP `https://docs.livekit.io/mcp` oder `lk docs`), nie aus dem Gedächtnis.
- **Profile sind Prompting:** Welches Profil, welche Lagen und welche Hinweise gelten, entscheidet der Owner des Agenten. Vorschläge als Entwurf markieren und freigeben lassen.
- **Standard ist aus:** Der Schalter ist aus, solange nichts anderes entschieden ist. Ausgeschaltet ändert das Paket nichts.
- **Kein Deploy, kein Push auf `main`, kein Schreiben in Produktionsdaten ohne ausdrückliche Freigabe.** Arbeit auf einem Branch mit PR.
- Gelten im Agenten-Repo eigene Regeln (`AGENTS.md`, `CLAUDE.md`), gehen sie diesem Skill vor.

## Ablauf

### 1. Agent verstehen

- Wo entsteht der `Agent` (oder die eigene Unterklasse)? Wo die `AgentSession`?
- Welches Modell, genau mit ID (`openai/gpt-live-1.1`, `google/gemini-3.8-live`, ein LLM in einer Kette)?
- `livekit-agents` mindestens 1.8.13? Sonst erst klären.
- Woher kommen Einstellungen je Gespräch (Dispatch-Metadaten, Webhook, Umgebungsvariable)?

### 2. Profil klären (Owner fragen)

Eingebaute Profile:

| Profil | Rolle |
| --- | --- |
| `stepsales_de` | Telesales, aus StepSales v2, getestet |
| `recruiting_de` | Recruiting (Entwurf) |
| `recruiting_bs` | Recruiting auf Bosnisch (Entwurf) |
| `support_de` | Kundensupport (Entwurf) |
| `projektmanagement_de` | Projektmanagement (Entwurf) |
| `social_media_de` | Social-Media-Management (Entwurf) |

Frage an den Owner: Welches Profil? Unverändert oder angepasst (Lagen, Hinweise, Sprache)? Bei Anpassung:

```bash
uv run python -m voice_hormones neu <profil> hormones.toml
uv run python -m voice_hormones pruefen hormones.toml
```

Andere Sprache (z. B. Bosnisch): Datei kopieren, alle Texte übersetzen, `language` setzen; Schlüssel der Lagen dürfen bleiben.

### 3. Paket eintragen

```bash
uv add "voice-hormones @ git+https://github.com/dsactivi-2/voice-hormones@v0.3.1"
```

Feste Version, nie `main`. Für den Deploy auf LiveKit Cloud das Wheel mitliefern (`uv build` im Paket-Repo, Datei nach `vendor/`, `uv add vendor/voice_hormones-0.3.1-py3-none-any.whl`), weil der Build das private Repo sonst nicht holen kann.

### 4. Schalter

```python
from voice_hormones import enabled, env_enabled

on, warnings = enabled(metadata.get("hormones_enabled"))   # nur Boolean true schaltet ein
# Test: on = env_enabled(os.getenv("HORMONES_ENABLED"))
```

### 5. Kit je Gespräch

```python
from voice_hormones import install

kit = install("<profil oder hormones.toml>", model=MODEL_ID, enabled=on)
```

`install()` wählt den Adapter aus `MODEL_ID`: `gpt-live…` → `GPTLiveAdapter`; `gemini-4-live` → `InstructionsAdapter`; andere `gemini…` → `TurnAdapter`; sonst `InstructionsAdapter`.

**GPT-Live 1 / 1.1** (zwei Prompts):

```python
llm = inference.DuplexModel(
    MODEL_ID, voice=VOICE,
    extra_kwargs={"responses_options": {"instructions": kit.backend_instructions(BACKEND_PROMPT)}},
)
agent = Agent(instructions=kit.voice_instructions(VOICE_PROMPT), tools=[*TOOLS, *kit.tools])
kit.bind(agent)
```

**Gemini Live und Kette aus STT, LLM und TTS** (ein Prompt):

```python
agent = Agent(instructions=kit.voice_instructions(PROMPT), tools=[*TOOLS, *kit.tools])
kit.bind(agent)
```

**Hermes-Agent (Nous Research):** kein `install()`, sondern das Hermes-Plugin `integrations/hermes/voice-hormones-lage/` aus dem Paket-Repo; Einrichtung ab v0.3.1 mit `hermes -p <profil> plugins install` (ohne Klon), Einstellungen `VOICE_HORMONES_ENABLED` und `VOICE_HORMONES_PROFILE` in der `.env` des Hermes-Profils, laut `docs/EINBAU.md`, Abschnitt „Hermes-Agent“. Entwurf, in Hermes noch nicht getestet. Für Einbau und Anpassen an eine Persönlichkeit den Skill `voice-hormones-hermes` nutzen.

**Text- oder Chat-Agent:** `install(..., model="text", adapter=ChatContextAdapter())` (LiveKit) oder `adapter=CallbackAdapter(fn)` (eigener Chatbot, `fn(bot, hinweis)` hängt eine System-Nachricht an).

**Charakter:** `install(..., baseline={"oxytocin": 0.55})`; dauerhaft im eigenen Profil. Nur nach Freigabe und Vergleichstest.

`kit.bind(agent)` muss vor dem ersten Tool-Aufruf passieren. Eigene Agent-Klasse: `kit.tools` wie eigene Tools übergeben, `kit.bind(self)` im Konstruktor.

### 6. Tags

Am Gesprächsende `kit.session_tags()` zu den Tags nehmen (`hormones:on`, `hormone_profile:<profil>`); leer, wenn aus.

### 7. Tests im Agenten-Repo

Mindestens:

- Aus: Prompt und Tools unverändert (`kit.voice_instructions(base) == base`, `kit.tools == []`).
- An: Tool `update_hormones` ist registriert, Prompt enthält den Abschnitt „Gesprächslage“.
- Bei GPT-Live: Backend-Prompt enthält den Abschnitt; Stimm-Prompt nicht.

Danach Vergleich im Gespräch, mit und ohne Modul, mit denselben Szenen: Todesfall oder Unfall, Ärger, Zeitdruck, Ironie, schlechte Geschäftszahlen. `uv run python -m voice_hormones simulieren <profil> <lage> ...` zeigt vorab, welches Profil wann kommt.

### 8. Übergabe

Im PR: welches Profil und wer es freigegeben hat, Modell und Adapter, Schalter-Quelle, Testergebnis, offene Punkte (Freigabe der Hinweise, EU AI Act: ob das als Emotionserkennung zählt).

## Checkliste

- [ ] Modell-ID und LiveKit-Version aus dem Code gelesen
- [ ] Profil vom Owner gewählt bzw. angepasst und freigegeben; `pruefen` grün
- [ ] Paket mit fester Version; Deploy-Weg (Wheel) geklärt
- [ ] Schalter aus fester Quelle, Standard aus
- [ ] `install(..., model=MODEL_ID, enabled=on)` je Gespräch
- [ ] Prompts über `voice_instructions()` und bei GPT-Live `backend_instructions()`
- [ ] `kit.tools` übergeben, `kit.bind(agent)` aufgerufen
- [ ] `kit.session_tags()` am Ende
- [ ] Tests im Agenten-Repo grün
- [ ] Vergleich mit und ohne Modul geplant oder gelaufen

## DS-Scripts Agenten-Wizard

Für Standardprofile beim Anlegen oder Bearbeiten die Gesprächsrolle wählen. Für ein individuell abgestimmtes deutsches Profil nach Freigabe die TOML-Datei mit --hormonprofil an den DS-Scripts-Wizard übergeben (ab ds-wizards 1.3.0). Die gespeicherte Kopie gehört zur Build-Version. Vor einem Deploy den Worker mit und ohne Modul anhand eines synthetischen Gesprächs prüfen.
