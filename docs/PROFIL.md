# Profil anlegen und anpassen

Ein Profil ist eine TOML-Datei. Sie enthält alles, was je Agent verschieden ist: Lagen, Werte, Regeln, Hinweise und Prompt-Abschnitte. Der Code ist für alle Agenten gleich.

Am schnellsten: ein eingebautes Profil kopieren und ändern.

```bash
uv run python -m voice_hormones neu support_de hormones.toml
# Datei bearbeiten, dann:
uv run python -m voice_hormones pruefen hormones.toml
uv run python -m voice_hormones simulieren hormones.toml frust:hoch geloest
```

`pruefen` meldet alle Fehler auf einmal, zum Beispiel einen fehlenden Hinweis oder ein unbekanntes Hormon.

## Aufbau der Datei

| Abschnitt | Inhalt | Ändern? |
| --- | --- | --- |
| `[meta]` | Name, Sprache, Abklingen (`decay`), Höchstzahl Hinweise (`max_hints`), Standard-Stärke, neutrale Lage, endgültige Profile (`terminal`), Vorspann jedes Hinweises (`hint_prefix`) | Name immer; Rest selten |
| `[intensities]` | Stärken und ihr Faktor, z. B. `niedrig = 0.5` | selten |
| `[hormones.<name>]` | Bedeutung und Grundwert (0 bis 1); der Grundwert ist der Regler für den Charakter | Grundwert ja, je Agent; die fünf Hormone sind für alle Rollen gleich |
| `[situations.<name>]` | Lagen: `text` (wann das Modell sie meldet) und `deltas` (Änderung je Hormon bei Stärke „mittel“) | **ja**, je Rolle |
| `[[rules]]` | Profile in Prüfreihenfolge mit Bedingungen; die letzte ohne Bedingung ist Start und Rückfall | Namen ja, Schwellen selten |
| `[directives]` | Hinweis an die Agentin je Profil | **ja**, je Rolle |
| `[texts]` | Toolname, Tool-Beschreibung, Prompt-Abschnitte `voice_section` und `backend_section` | **ja**, Sprache und Rolle |

### Lagen

```toml
[situations.zeitdruck]
text = "hat keine Zeit, ist bei der Arbeit, will es kurz"
deltas = { cortisol = 0.05, adrenalin = 0.45 }
```

Vor jeder Meldung rücken alle Werte um `decay` (Standard 30 %) zum Grundwert zurück, dann kommen die `deltas` mal Faktor der Stärke dazu. Werte bleiben zwischen 0 und 1.

Zwei besondere Lagen setzen feste Werte und ein Profil sofort:

```toml
[situations.schlechte_nachricht]
text = "nennt ein echtes Unglück: Todesfall, Unfall, schwere Krankheit, Notfall"
set = { cortisol = 0.30, dopamin = 0.00, oxytocin = 0.90, adrenalin = 0.00, gaba = 0.90 }
force_profile = "anteilnahme"
overrides_terminal = true   # gilt auch nach „beenden“

[situations.endgueltiges_nein]
text = "will endgültig nicht weitersprechen oder sagt „nicht mehr anrufen“"
set = { gaba = 1.00 }
force_profile = "beenden"
```

### Regeln

```toml
[[rules]]
profile = "deeskalation"
when = [["cortisol", ">=", 0.60]]
```

Das erste Profil, dessen Bedingungen alle passen, gilt. Vergleiche: `>=`, `>`, `<=`, `<`. Profile in `terminal` bleiben bis zum Gesprächsende; danach gibt es keine Hinweise mehr, außer eine Lage mit `overrides_terminal`.

### Hinweise

```toml
[directives]
tempo = "Die Person hat wenig Zeit. Sag den Kern in einem Satz und biete einen Rückruf an."
```

Jeder Hinweis beginnt mit `hint_prefix`. Der sagt, dass er alle früheren ersetzt; das ist bei GPT-Live nötig, weil angehängte Hinweise nicht gelöscht werden können. Höchstens etwa 1 500 Zeichen je Hinweis (Grenze bei GPT-Live: 500 Tokens).

### Prompt-Abschnitte

- `voice_section`: kommt an den Prompt der Agentin. Sagt ihr, wann sie die Lage melden lässt und dass sie Hinweise nie ausspricht.
- `backend_section`: sagt dem Modell, das die Tools aufruft, wie es `update_hormones` nutzt. Muss den Platzhalter `{situations}` enthalten; dort setzt das Paket die Liste der Lagen ein.

## Rollen

| Profil | Lagen (Auswahl) | Ziel-Profil bei gutem Verlauf | Wärme-Profil |
| --- | --- | --- | --- |
| `stepsales_de` | `kaufsignal`, `einwand`, `skepsis` | `abschluss` | `waerme` |
| `recruiting_de` | `zusage`, `unsicher`, `einwand` | `naechster_schritt` | `ermutigen` |
| `recruiting_bs` | wie `recruiting_de`, Texte auf Bosnisch | `naechster_schritt` | `ermutigen` |
| `support_de` | `problem_klar`, `geloest`, `frust` | `abschluss` | `geduld` |
| `projektmanagement_de` | `entscheidung`, `blocker`, `ueberlastung`, `konflikt` | `festhalten` | `unterstuetzen` |
| `social_media_de` | `freigabe`, `kritik`, `markenzweifel` | `freigabe_holen` | `waerme` |

Alle Rollen haben `deeskalation`, `tempo`, `beenden`, `anteilnahme` und `standard`. Alle außer `stepsales_de` sind Entwürfe.

## Andere Sprache

Profil kopieren und alle Texte übersetzen: `text` der Lagen, `[directives]`, `hint_prefix`, `[texts]`. Die Namen der Lagen und Profile (`zeitdruck`, `tempo`) dürfen bleiben; sie sind nur Schlüssel. `language` in `[meta]` anpassen.
