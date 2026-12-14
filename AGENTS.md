# AGENTS.md – voice-hormones

Vertrag für alle Coding-Agents (Claude Code, Codex, Cursor …) und Menschen, die in diesem Repo arbeiten.

## Worum es geht

Python-Paket für LiveKit-Voice-Agents: Gesprächslage als Zustand aus fünf Hormonwerten, ein Kern für alle Agenten, ein Adapter je Modell, ein Profil je Agent. Ausgelagert aus StepSales v2 (`dsactivi-2/StepSales_v2`, #360, ADR-0033). Owner: Denis.

Wer das Paket in einen **anderen** Agenten einbauen will: Skill [`plugins/voice-hormones/skills/voice-hormones-einbau/SKILL.md`](plugins/voice-hormones/skills/voice-hormones-einbau/SKILL.md) und [`docs/EINBAU.md`](docs/EINBAU.md). Dieses Dokument regelt die Arbeit **an** diesem Repo.

## Aufbau

```
src/voice_hormones/
  profile.py      Profil laden und prüfen (TOML), eingebaute Profile
  engine.py       reine Rechnung: Abklingen, Änderungen, Profil
  controller.py   Tool update_hormones, Meldungen nacheinander, Rücknahme, Wiederholung
  adapters.py     GPT-Live, Gemini (Turn oder Ersetzen), Kette aus STT, LLM und TTS
  kit.py          install(): Einbau in einem Schritt, Adapter aus der Modell-ID
  prompt.py       Prompt-Abschnitte und Tabellen aus dem Profil
  switch.py       Schalter (nur Boolean true schaltet ein)
  hermes.py       Einbau in Hermes-Agenten: Tool und Hook pre_llm_call, ohne LiveKit
  __main__.py     Kommandozeile: liste, neu, pruefen, tabellen, simulieren
  profiles/*.toml eingebaute Profile
tests/            ohne Netz; golden_stepsales.json = Verläufe aus StepSales v2
docs/             EINBAU.md, PROFIL.md, ADAPTER.md, MODELLE.md (Modell-Recherche), SKILLS.md (Plugin je Coding-Agent)
benchmark/        erfundene Test-Szenarien je Profil (Entwurf)
integrations/hermes/voice-hormones-lage/  Hermes-Plugin, das Hermes-Agenten eine Gesprächslage gibt
scripts/          skill-pakete.sh: Upload-Pakete für claude.ai (.plugin, .skill); hermes-vendor.sh: Paket ins Hermes-Plugin kopieren (nach jeder Änderung an src/)
plugins/voice-hormones/  Plugin für Claude, Codex und Hermes mit den Skills Einbau, Profil, Anweisungen, Hermes (docs/SKILLS.md)
.claude-plugin/   Marktplatz für Claude Code
.agents/plugins/  Marktplatz für Codex
```

## Regeln

- **Verhalten von `stepsales_de` bleibt 1:1 wie in StepSales v2.** `test_same_results_as_stepsales_v2` darf nie angepasst werden, um eine Änderung durchzulassen. Wer das Verhalten ändern will, braucht eine Entscheidung des Owners und neue Golden-Daten aus StepSales.
- **Profile sind Prompting.** Lagen, Hinweise und Prompt-Abschnitte ändert nur, wer vom Owner des jeweiligen Agenten freigegeben ist. Profile außer `stepsales_de` sind als Entwurf markiert, bis sie freigegeben sind.
- **Modell-IDs und SDK-Verhalten immer live nachschlagen** (LiveKit-Docs-MCP `https://docs.livekit.io/mcp` oder `lk docs`), nie aus dem Gedächtnis. Quelle und Datum in `docs/ADAPTER.md` und im Docstring von `adapters.py`.
- **Der Grund aus dem Tool wird nie gespeichert oder geloggt** (Test `test_reason_is_never_logged`).
- **Ein Adapter wirft nie.** Fehler ergeben `False`.
- **Aus heißt aus:** Mit `enabled=False` ändert das Kit weder Prompt noch Tools (Test `test_off_changes_nothing`).
- Keine Secrets, keine echten Personendaten, keine echten Transkripte im Repo.
- Sprache: Doku und Texte Deutsch; Code und Bezeichner Englisch.

## Arbeitsweise

- `main` nur per PR. Branch `<type>/<kurz>`, Conventional Commits.
- Versionen nach SemVer; jede Änderung in `CHANGELOG.md`; Releases als Git-Tag `vX.Y.Z`, damit Agenten eine feste Version installieren.
- Ohne Freigabe des Owners nie: Release-Tag setzen, Force-Push, Löschen.
- Doku im selben PR: neues Profil → `README.md`, `docs/PROFIL.md`, Tabelle im Skill `voice-hormones-einbau` und Szenarien unter `benchmark/szenarien/`; neuer Adapter → `docs/ADAPTER.md`, `README.md`, `kit.adapter_for` und Test; Plugin oder Skill geändert → `docs/SKILLS.md`.
- Jede Änderung an `src/voice_hormones/`: danach `bash scripts/hermes-vendor.sh` (Kopie im Hermes-Plugin); `test_vendored_copy_matches_src` schlägt sonst fehl.
- Neue Version: gleich setzen in `pyproject.toml`, `src/voice_hormones/__init__.py`, `plugins/voice-hormones/plugin.json`, `plugins/voice-hormones/.claude-plugin/plugin.json` und in den Einbau-Befehlen (`@vX.Y.Z` in `README.md`, `docs/EINBAU.md`, Skill `voice-hormones-einbau`); `tests/test_skills.py` prüft die Manifeste.

## Befehle

| Zweck | Befehl |
| --- | --- |
| Setup | `uv sync` |
| Tests (ohne Netz) | `uv run pytest` |
| Lint / Format | `uv run ruff check src tests` · `uv run ruff format src tests` |
| Profil prüfen | `uv run python -m voice_hormones pruefen <profil>` |
| Wheel bauen | `uv build` |
