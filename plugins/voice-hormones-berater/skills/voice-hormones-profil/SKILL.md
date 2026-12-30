---
name: voice-hormones-profil
description: Richtet ein Profil für voice-hormones ein und konfiguriert es – Rolle wählen, Lagen und Werte anpassen, Charakter über Grundwerte einstellen, Sprache wechseln, prüfen, simulieren und Test-Szenarien schreiben. Verwenden, wenn ein Agent ein eigenes oder angepasstes Hormon-Profil bekommt oder sich die Gesprächslage anders verhalten soll.
---

# voice-hormones: Profil einrichten und konfigurieren

Ein Profil ist eine TOML-Datei. Darin steht alles, was je Agent verschieden ist: welche Lagen das Modell melden kann, wie sich die fünf Werte ändern, welches Profil wann gilt und welche Hinweise die Agentin bekommt. Der Code ist für alle Agenten gleich.

Quelle der Wahrheit ist `docs/PROFIL.md` im Repo `dsactivi-2/voice-hormones`. Ist es erreichbar, lies es zuerst; es geht diesem Skill vor. Die Texte im Profil (Lagen, Hinweise, Prompt-Abschnitte) schreibst du mit dem Skill `voice-hormones-anweisungen`. Welche Hormone ein Einsatzfall braucht und welche Werte passen, sagt der Skill `voice-hormones-dosierung`; dieser Skill trägt sie ein.

## Regeln

- **Profile sind Prompting.** Ein Profil entscheidet, wie die Agentin auf Menschen reagiert. Wähle oder ändere es nie allein: Mach einen Vorschlag, markiere ihn als **Entwurf** und lass ihn vom Owner des Agenten freigeben.
- **`stepsales_de` nie ändern.** Es ist 1:1 wie in StepSales v2 und durch einen Golden-Test geschützt. Wer etwas anderes will, kopiert es.
- **Eingebaute Profile nicht im Agenten-Repo überschreiben.** Für Änderungen eine eigene Datei `hormones.toml` im Agenten-Repo anlegen.
- **Nichts erfinden:** keine Lagen oder Regeln, die der Owner nicht beschrieben hat. Fehlt eine Angabe, fragen.
- Keine echten Personen, Gespräche oder Transkripte in Profilen oder Szenarien.

## Ablauf

### 1. Rolle und Ausgangsprofil klären

Eingebaute Profile (Liste: `uv run python -m voice_hormones liste`):

| Profil | Rolle | Stand |
| --- | --- | --- |
| `stepsales_de` | Telesales | getestet |
| `recruiting_de` | Recruiting | Entwurf |
| `recruiting_bs` | Recruiting auf Bosnisch | Entwurf |
| `support_de` | Kundensupport | Entwurf |
| `projektmanagement_de` | Projektmanagement | Entwurf |
| `social_media_de` | Social Media | Entwurf |

Frag den Owner: Welche Rolle hat der Agent, in welcher Sprache spricht er, passt ein eingebautes Profil unverändert? Passt es unverändert, ist hier Schluss: der Name des Profils geht an `install()`.

### 2. Kopie anlegen

```bash
uv run python -m voice_hormones neu <ausgangsprofil> hormones.toml
```

In der Datei zuerst `[meta] name` auf einen eigenen Namen setzen, zum Beispiel `lina_recruiting_bs`.

### 3. Anpassen – was wofür

| Abschnitt | Was du änderst | Wann |
| --- | --- | --- |
| `[situations.<lage>]` | `text` (wann das Modell sie meldet) und `deltas` (Änderung je Hormon) | Rolle hat andere typische Lagen |
| `[hormones.<name>] baseline` | Grundwert 0 bis 1 | Charakter: höher heißt, die Agentin kippt schneller in das passende Profil |
| `[[rules]]` | Reihenfolge und Schwellen der Profile | selten; nur mit Grund |
| `[directives]` | Hinweis je Profil | Ton und Verhalten je Lage (Skill `voice-hormones-anweisungen`) |
| `[meta]` | `decay`, `max_hints`, `terminal` | selten |

Regler für den Charakter (gemeint sind die Grundwerte im Profil, nicht das Artefakt „Hormon-Regler“):

| Grundwert höher | Wirkung |
| --- | --- |
| `oxytocin` | schneller warm und ermutigend |
| `dopamin` | geht früher auf den nächsten Schritt oder Abschluss |
| `cortisol` | schaltet schneller auf ruhig und deeskalierend |
| `adrenalin` | wird schneller kurz und knapp |
| `gaba` | zieht sich schneller zurück und beendet eher |

Ein Hormon, das der Einsatzfall nicht braucht, wird nicht nur auf Grundwert 0 gesetzt: Es muss auch aus den `deltas` aller Lagen heraus, sonst löst es sein Profil weiter aus (Schritte in `voice-hormones-dosierung`, „Ein Hormon abschalten“).

Zum Ausprobieren ohne Dateiänderung: `install(..., baseline={"oxytocin": 0.55})`. Dauerhaft gehört der Wert ins Profil. Jede Änderung wirkt wie eine Prompt-Änderung: vorher und nachher mit denselben Szenarien testen.

Feste Bausteine, die jedes Profil behalten soll:

- Eine Lage `neutral` ohne `deltas`.
- `schlechte_nachricht` mit `set`, `force_profile = "anteilnahme"` und `overrides_terminal = true`. Der Text grenzt ab: echtes Unglück ja, geschäftliche Probleme nein.
- `endgueltiges_nein` mit `force_profile = "beenden"`.
- `terminal = ["anteilnahme", "beenden"]`.
- Als letzte Regel `standard` ohne Bedingung.

### 4. Andere Sprache

Datei kopieren und **alle Texte** übersetzen: `text` der Lagen, `[directives]`, `hint_prefix`, alles in `[texts]` außer `tool_name`, `ack` und `pending_key`. Die Schlüssel der Lagen und Profile (`zeitdruck`, `tempo`) bleiben; sie sind nur Bezeichner. `[meta] language` setzen. Beispiel: `recruiting_bs` ist die bosnische Fassung von `recruiting_de`. Die Übersetzung von einer Muttersprachlerin oder einem Muttersprachler prüfen lassen.

### 5. Prüfen und simulieren

```bash
uv run python -m voice_hormones pruefen hormones.toml
uv run python -m voice_hormones simulieren hormones.toml unsicher zusage:hoch schlechte_nachricht
uv run python -m voice_hormones tabellen hormones.toml
```

`pruefen` meldet alle Fehler auf einmal. `simulieren` zeigt für eine Folge von Lagen, welches Profil gilt und wann ein Hinweis kommt; so siehst du die Wirkung einer Änderung, bevor ein Modell beteiligt ist.

### 6. Szenarien schreiben

Für den Vergleich mit und ohne Modul und zwischen Modellen. Format wie `benchmark/szenarien/*.json` im Paket-Repo:

- Je Lage mindestens ein kurzer, **erfundener** Gesprächsausschnitt, der letzte Satz von der Person, dazu `erwartet` = die Lage.
- Mindestens eine **Falle**: klingt schlimm, ist aber geschäftlich („die Zahlen sind mies“), erwartet nicht `schlechte_nachricht`.
- Mindestens drei **Gegenproben** ohne Lagewechsel, `erwartet: null`.
- Spricht die Zielgruppe eine andere Sprache, dieselben Fälle auch in dieser Sprache.

Auch die Szenarien sind Entwurf, bis der Owner sie freigibt.

### 7. Übergabe

Im PR: Ausgangsprofil, was geändert wurde und warum, Ausgabe von `pruefen` und `simulieren`, wer freigegeben hat oder dass die Freigabe noch fehlt.

## Checkliste

- [ ] Rolle, Sprache und Ausgangsprofil mit dem Owner geklärt
- [ ] Eigene Datei mit eigenem `name`, eingebaute Profile unverändert
- [ ] Feste Bausteine vorhanden (`neutral`, `schlechte_nachricht`, `endgueltiges_nein`, `terminal`, `standard` zuletzt)
- [ ] `pruefen` grün, `simulieren` plausibel
- [ ] Szenarien mit Falle und Gegenproben
- [ ] Als Entwurf markiert, Freigabe angefragt
