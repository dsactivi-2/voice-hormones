# Installation

Das Plugin gibt es einmal, mit drei Einstiegen: `.claude-plugin/plugin.json` für Claude, `plugin.json` (Agent Plugins 1.0.0) für Codex, `plugin.yaml` mit `__init__.py` für Hermes.

## Claude Desktop und claude.ai

1. Paket bauen oder die fertige Datei nehmen:
   ```bash
   bash scripts/pakete.sh        # legt dist/voice-hormones-berater.plugin an
   ```
2. Auf der Seite „Plugins“ über „Add“ → „Upload plugin“ hochladen, soweit die Organisation das erlaubt.
3. Alte Einträge abschalten, sonst sind Skills doppelt. Unter „Your plugins“ → „Show all“ beim Eintrag das Drei-Punkte-Menü öffnen: „Disable“ schaltet ab und behält ihn, „Remove“ entfernt ihn. Betroffen:
   - Plugin `voice-hormones` (seine vier Skills stecken in diesem Plugin)
   - einzelne Skills `voice-hormones-dosierung`, `voice-hormones-einbau`, `voice-hormones-profil`, `voice-hormones-anweisungen`
   - ältere Versionen von `voice-hormones-berater`, falls sie nicht ersetzt wurden
4. Neuen Chat öffnen und prüfen: Jeder der sechs Skills steht genau einmal in der Liste, mit dem Präfix `voice-hormones-berater:`.

Updates kommen nicht von selbst. Nach einer neuen Version erneut hochladen.

## Claude Code

Über den Marktplatz, der in diesem Repo liegt:

```
/plugin marketplace add dsactivi-2/voice-hormones-berater
/plugin install voice-hormones-berater@activi-voice-hormones-berater
```

Oder aus einem Klon, ohne Installation: `claude --plugin-dir <Pfad zum Klon>`.

Getestet mit Claude Code 2.1.353 aus einem lokalen Klon: `claude plugin validate .` besteht (Hinweis: kein Icon), Marktplatz hinzugefügt, Plugin installiert und eingeschaltet. Mit der GitHub-Adresse erst testbar, wenn das Repo dort liegt.

## Hermes

```bash
hermes -p <profil> plugins install dsactivi-2/voice-hormones-berater --enable
hermes -p <profil> tools enable --platform cli skills
hermes gateway restart        # nur wenn ein Gateway läuft
```

- Kontrolle: `hermes -p <profil> plugins list --plain --no-bundled` zeigt `enabled … voice-hormones-berater`.
- Skills aus Plugins stehen in Hermes nicht in `hermes skills list`. Geladen wird mit `skill_view("voice-hormones-berater:voice-hormones-dosierung")`. Im Auftrag den Skill deshalb mit Namen nennen. Hermes nennt beim Laden die übrigen fünf Skills des Plugins mit.
- Nachschlagedateien eines Plugin-Skills liefert `skill_view` nicht aus (Hermes 0.19.0 gibt bei `file_path` wieder die SKILL.md zurück). Der Agent liest sie als Datei: `~/.hermes/profiles/<profil>/plugins/voice-hormones-berater/skills/voice-hormones-dosierung/references/katalog.md`, beim Standardprofil unter `~/.hermes/plugins/…`.
- Der Berater-Agent (`agents/hormon-berater.md`) ist ein Claude-Baustein. In Hermes übernimmt der Skill `hormon-berater-anleitung` den Ablauf.
- `hermes plugins` kennt `install`, `update`, `remove`, `list`, `enable`, `disable`. Einen Befehl `validate` gibt es in 0.19.0 nicht.
- Nur Skills aus eigenen Quellen installieren. Ein Hub-Skill mit ähnlichem Namen ist nicht dieses Plugin.

Getestet mit Hermes 0.19.0 in einer leeren Umgebung, installiert aus einem lokalen Klon: Plugin eingeschaltet, sechs Skills angemeldet, zwei davon über `skill_view` geladen. Nicht getestet: ein Gespräch, in dem ein Modell die Skills benutzt, und die Installation über die GitHub-Adresse.

## Codex

`plugin.json` im Wurzelordner folgt dem Format Agent Plugins 1.0.0 mit OpenAI-Angaben unter `extensions.com.openai`. Ein Marktplatz-Eintrag für Codex liegt in diesem Repo nicht. Nicht getestet.

## Was das Plugin braucht

Nichts außer dem Agenten selbst. Keine MCP-Server, keine Umgebungsvariablen, keine Secrets. Für `pruefen` und `simulieren` braucht der Agent einen Klon von `dsactivi-2/voice-hormones`. Installiert verlangt das Paket Python 3.12 oder 3.13; die Kommandozeile läuft im Klon auch ohne Installation mit `PYTHONPATH=src python3 -m voice_hormones …`. Alles Weitere in [ABHAENGIGKEITEN.md](ABHAENGIGKEITEN.md).
