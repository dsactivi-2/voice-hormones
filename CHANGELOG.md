# Changelog

## [Unreleased]

### Added
- [Recherche zu Wissen und Verkaufsmethodik für Voice-Agents](docs/forschung/WISSEN-RECHERCHE.md) als Entwurf mit Architekturvorschlag und Testplan für Vertrieb und Recruiting.

## [0.3.1] – 2026-12-14

### Fixed
- Hermes-Plugin `voice-hormones-lage` (Issue #11): Lädt jetzt auch nach `hermes plugins install` (Kopie ohne Klon). Das Paket liegt mitgeliefert unter `_vendor/` (Skript `scripts/hermes-vendor.sh`, Test prüft Gleichheit mit `src/`). Reihenfolge beim Laden: `VOICE_HORMONES_SRC`, `_vendor/`, installiertes Paket, Klon.
- Einstellungen werden zusätzlich aus der `.env` des Hermes-Profils gelesen (`<profil>/plugins/…` → `<profil>/.env`), weil Hermes sie im Gateway-Betrieb nicht in die Umgebung des Prozesses lädt. Profil-Werte gehen vor. Es werden nur die drei Schlüssel `VOICE_HORMONES_*` gelesen.

### Changed
- Guide `voice-hormones-hermes`, `docs/EINBAU.md` und Plugin-README: Installation mit `hermes plugins install`, Einstellungen je Profil, Toolset `skills` für `skill_view`.

## [0.3.0] – 2026-12-14

### Added
- Skill `voice-hormones-hermes` mit Guide `references/guide.md`: Logik der Gesprächslage, Einbau in Hermes-Agenten, Anpassen an eine gewünschte Persönlichkeit (Wunsch → Grundwerte, Lagen, Regeln, Hinweise), Umstellen auf Chat, Prüfen und Simulieren. Plugin `voice-hormones` hat damit vier Skills.
- Hermes-Agenten (Nous Research): Modul `voice_hormones.hermes` und Hermes-Plugin `integrations/hermes/voice-hormones-lage/` (Entwurf). Tool `update_hormones` über `ctx.register_tool`, Hinweis im Tool-Ergebnis und je Turn über den Hook `pre_llm_call`, Zustand je `conversation_id`, an und aus über `VOICE_HORMONES_ENABLED`. Doku in `docs/EINBAU.md`, `docs/ADAPTER.md`, README, Skill `voice-hormones-einbau`; Tests `tests/test_hermes.py`.

### Changed
- Die LiveKit-Teile (`HormoneController`, `install`, `HormoneKit`) werden nur geladen, wenn `livekit-agents` installiert ist; `voice_hormones.hermes` läuft ohne.

## [0.2.0] – 2026-12-13

### Changed
- Plugin in einen eigenen Ordner `plugins/voice-hormones/` verschoben (Skills jetzt unter `plugins/voice-hormones/skills/`). Ein Ordner für alle drei: `.claude-plugin/plugin.json` für Claude, `plugin.json` im Format Agent Plugins 1.0.0 für Codex und Hermes. Neu: Marktplatz für Codex unter `.agents/plugins/marketplace.json`. `.codex-plugin/` entfällt.

### Added
- Skills `voice-hormones-profil` (Profil einrichten und konfigurieren) und `voice-hormones-anweisungen` (Hinweise, Lagen und Prompts schreiben); Plugin und Marktplatz für Claude Code (`.claude-plugin/`), Plugin-Manifest für Codex (`.codex-plugin/`), Anleitung für Claude Code, claude.ai, Codex und Hermes in `docs/SKILLS.md`, Skript `scripts/skill-pakete.sh` für Upload-Pakete.
- Profil `recruiting_bs` (Entwurf): Recruiting auf Bosnisch, Übersetzung von `recruiting_de` mit gleichen Lagen, Werten und Regeln; Szenarien `benchmark/szenarien/recruiting_bs.json`.
- Benchmark: erfundene Test-Szenarien je eingebautem Profil unter `benchmark/szenarien/` (Entwurf), Recruiting zusätzlich auf Bosnisch; Test `tests/test_szenarien.py`.
- Doku: `docs/MODELLE.md`, Recherche (Stufe 1, Entwurf) zu den Kandidaten GPT-Live 1.1 mit Luna, Terra und Sol, Gemini 3.8 Live, Gemini 4 Live, Grok Voice, Claude und Qwen 4 in der Kette; Plan für den Benchmark.
- Doku: `docs/MODELLE.md`, Vergleich der GPT-Live-Backends (GPT-5.6 und GPT-6) mit Preis, Latenz und Vorauswahl.
- CI: Workflow `Security` mit Secret-Scan (gitleaks) und Prüfung der Abhängigkeiten aus `uv.lock` (pip-audit), wie in StepSales v2; läuft bei PR, Push auf `main`, montags und von Hand.

## [0.1.0] – 2026-12-13

### Added
- Kern aus StepSales v2 (#360) ausgelagert: Rechnung, Controller mit Tool `update_hormones`, Rücknahme bei nicht angekommenem Hinweis, Wiederholung bei endgültigen Profilen, Meldungen nacheinander.
- Profile als TOML mit Prüfung; eingebaut: `stepsales_de` (1:1 wie StepSales v2, Golden-Test), Entwürfe `recruiting_de`, `support_de`, `projektmanagement_de`, `social_media_de`.
- Adapter: `GPTLiveAdapter` (GPT-Live 1 und 1.1), `TurnAdapter` (Gemini 3.8 Live), `InstructionsAdapter` (Gemini 4 Live, Kette aus STT, LLM und TTS), `AutoAdapter`.
- `install()`: Einbau in einem Schritt, Adapter aus der Modell-ID.
- Text- und Chat-Agenten: `ChatContextAdapter` (LiveKit, hängt eine System-Nachricht an) und `CallbackAdapter` (eigener Chatbot).
- Charakter je Agent: `install(..., baseline={...})` bzw. `HormoneProfile.tuned()`.
- Kommandozeile: `liste`, `neu`, `pruefen`, `tabellen`, `simulieren`.
- Doku: `README.md`, `docs/EINBAU.md`, `docs/PROFIL.md`, `docs/ADAPTER.md`, `AGENTS.md`; Skill `skills/voice-hormones-einbau`.

Gemeinsamer Entwicklungsmarktplatz für voice-hormones 0.3.1 und voice-hormones-berater 0.5.2. Im lokalen Checkout installieren: `codex plugin marketplace add .`, dann `codex plugin add voice-hormones-berater@activi-voice-hormones`.
