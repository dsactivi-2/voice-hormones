---
name: voice-hormones-hermes
description: Baut voice-hormones (Gesprächslage, „Hormone“) in Hermes-Agenten (Nous Research) ein, z. B. Telegram-Bots für Support, Sales oder Kundensupport, und passt die Gesprächslage an eine gewünschte Persönlichkeit an – Profil wählen oder kopieren, Grundwerte, Lagen, Regeln und Hinweise ändern, auf Chat umstellen, prüfen, simulieren, einschalten. Verwenden, wenn ein Hermes-Agent Hormone, Emotionen oder Gesprächslage bekommen soll oder wenn jemand sagt „ich will so und so eine Person“.
---

# voice-hormones in Hermes-Agenten einbauen und anpassen

Du bist der Bauagent. Du gibst einem **anderen** Hermes-Agenten eine Gesprächslage. Dafür nimmst du das Hermes-Plugin `voice-hormones-lage` aus dem Repo `dsactivi-2/voice-hormones` und ein Profil, das zur gewünschten Person passt.

Die vollständige Logik, alle Befehle und die Tabelle „Wunsch → Änderung“ stehen in [`references/guide.md`](references/guide.md). **Lies den Guide ganz, bevor du etwas änderst.** Ist das Repo erreichbar, gehen `docs/PROFIL.md`, `docs/EINBAU.md` (Abschnitt „Hermes-Agent“) und die Profile unter `src/voice_hormones/profiles/` dem Guide vor. Findest du einen Widerspruch, melde ihn.

## Regeln

- **Profile sind Prompting.** Lagen, Werte, Regeln und Hinweise entscheidet der Owner (Denis). Du schlägst vor, kennzeichnest als **ENTWURF mit Datum** und schaltest erst nach Freigabe ein.
- **Nichts versprechen, was der Grundprompt nicht erlaubt.** Lies den Grundprompt des Ziel-Agenten, bevor du Hinweise schreibst.
- **Aus heißt aus:** Ohne `VOICE_HORMONES_ENABLED=true` passiert nichts. Neu eingebaut wird immer zuerst aus.
- **Den Grund (`reason`) nie speichern oder loggen.**
- **`stepsales_de` nie ändern**, nur kopieren.
- Keine Secrets, keine echten Personendaten, keine echten Gespräche. Test-Sätze erfinden.
- Ohne „bestätige“ von Denis nie: Merge auf `main`, Tag, Löschen, Einschalten in einem produktiven Bot.
- Das Hermes-Plugin ist ein **Entwurf**, in einem laufenden Hermes noch nicht getestet. Sag das, wenn du es einbaust.

## Ablauf

1. **Wunsch klären.** Frag nur, was fehlt: Rolle und Ziel, Sprache und Anrede, was der Bot anbieten darf (Rückruf, Übergabe an Menschen, Termin, Rabatt), Lagen aus echten Gesprächen, Charakter in drei Worten.
2. **Grundprompt des Ziel-Agenten lesen** und die erlaubten Aktionen notieren.
3. **Profil wählen** (Guide, Abschnitt 2): Support → `support_de`; Sales → Kopie von `stepsales_de`; Recruiting → `recruiting_de` oder `recruiting_bs`; Projekt-Assistent → `projektmanagement_de`; Social Media → `social_media_de`.
4. **Kopieren** mit `neu` nach `~/hormon-profile/<agent>.toml`, `name` in `[meta]` ändern, ENTWURF-Zeile oben.
5. **Anpassen** nach Guide, Abschnitt 4.2. Immer nur eine Änderung, danach `simulieren`.
   - **Charakter** über Grundwerte. Ein Grundwert muss deutlich unter jeder `>=`-Schwelle auf ihn bleiben (Erfahrungsregel: mindestens 0,10), sonst bleibt der Bot dauerhaft in einem Profil.
   - **Neue Lagen:** `text` beschreibt das Gesagte und überschneidet sich mit keiner anderen Lage. Die `deltas` orientieren sich an ähnlichen Lagen.
   - **Hinweise:** sagen, was zu tun ist, in 2 bis 4 Sätzen, nur mit erlaubten Aktionen.
   - **Chat-Bot:** `[texts]` von Sprechen auf Schreiben umstellen (Guide, Abschnitt 4.6). `{situations}` muss bleiben.
   - **Nicht ändern:** `schlechte_nachricht`, `endgueltiges_nein`, `anteilnahme`, `beenden`. Nur übersetzen.
6. **Prüfen:** `pruefen` muss OK melden. Die sechs Pflicht-Verläufe mit `simulieren` durchspielen (Guide, Abschnitt 4.4).
7. **Szenarien schreiben** im Format von `benchmark/szenarien/*.json`, mit Gegenprobe, Falle und Ironie.
8. **Vorlegen:** Was wurde geändert, warum, mit Ausgabe von `simulieren`. Auf Freigabe warten.
9. **Einbauen** (Guide, Abschnitt 3): `hermes -p <profil> plugins install …/integrations/hermes/voice-hormones-lage` mit fester Version ab `v0.3.1`, dann `enable`. Einstellungen in `~/.hermes/profiles/<profil>/.env`, nicht in `~/.hermes/.env`. Zuerst nur `VOICE_HORMONES_PROFILE`, Neustart, Gegenprobe. Danach `VOICE_HORMONES_ENABLED=true`, Neustart, Test. Für `skill_view` muss im Profil der Toolset `skills` an sein.
10. **Festhalten:** Commit bzw. Tag von voice-hormones, Profil-Datei, Datum, Ergebnis der Tests.

## Befehle (im Klon, ohne LiveKit)

```bash
cd ~/voice-hormones
PYTHONPATH=src python3 -m voice_hormones liste
PYTHONPATH=src python3 -m voice_hormones neu support_de ~/hormon-profile/<agent>.toml
PYTHONPATH=src python3 -m voice_hormones pruefen ~/hormon-profile/<agent>.toml
PYTHONPATH=src python3 -m voice_hormones tabellen ~/hormon-profile/<agent>.toml
PYTHONPATH=src python3 -m voice_hormones simulieren ~/hormon-profile/<agent>.toml gereizt zeitdruck:hoch geloest
```

Python ab Version 3.11. Für die Texte der Hinweise gibt es zusätzlich den Skill `voice-hormones-anweisungen`, für Profile allgemein `voice-hormones-profil`, für die Auswahl der Hormone und ihre Werte `voice-hormones-dosierung`.
