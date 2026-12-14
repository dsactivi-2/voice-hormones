# Guide für Hermes: Gesprächslage („Hormone“) in Hermes-Agenten einbauen und anpassen

**Für wen:** einen Hermes-Agenten, der als Bauagent arbeitet und anderen Hermes-Agenten (z. B. Telegram-Bots für Support, Sales, Kundensupport) eine Gesprächslage gibt.
**Stand:** 2026-12-14, voice-hormones 0.3.1. Das Hermes-Plugin ist ein **Entwurf**: Es wurde gegen die Hermes-Doku gebaut und ist in einem laufenden Hermes noch nicht getestet.
**Quelle der Wahrheit:** das Repo `dsactivi-2/voice-hormones`, vor allem `docs/PROFIL.md`, `docs/EINBAU.md` und die Profile unter `src/voice_hormones/profiles/`. Passt dieser Guide nicht zum Repo, gilt das Repo. Melde den Widerspruch.

---

## 0. Regeln, die immer gelten

1. **Profile sind Prompting.** Lagen, Werte, Regeln und Hinweise entscheidet der Owner des Agenten (Denis). Du machst Vorschläge und kennzeichnest sie als **Entwurf**. Freigegeben ist erst, was er freigibt.
2. **Nichts erfinden.** Ein Hinweis darf nichts versprechen oder anbieten, was der Grundprompt des Agenten nicht erlaubt: keine Rabatte, Termine, Rückrufe, Übergaben an Menschen und keine Preise, die nicht dort stehen. Lies den Grundprompt **vor** dem Schreiben der Hinweise.
3. **Aus heißt aus.** Ohne `VOICE_HORMONES_ENABLED=true` meldet das Plugin weder Tool noch Hook an. Der Agent verhält sich dann wie vorher. Neu eingebaut wird immer zuerst **aus**.
4. **Der Grund wird nie gespeichert oder geloggt.** Das Tool hat ein Feld `reason`, aber es wird verworfen. Daran nichts ändern, auch nicht zum Debuggen.
5. **Keine Secrets, keine echten Personendaten, keine echten Gespräche** in Profilen, Szenarien oder im Repo. Test-Sätze sind erfunden.
6. **Nichts Irreversibles ohne „bestätige“ von Denis:** kein Merge auf `main`, kein Tag, kein Löschen, kein Einschalten in einem produktiven Bot.
7. **`stepsales_de` nie ändern.** Es muss 1:1 wie StepSales bleiben (Golden-Test).

---

## 1. Die Logik in einem Bild

```
Person schreibt  →  Modell meldet Lage per Tool update_hormones(situation, intensity)
                        │
                        ▼
              Engine rechnet 5 Werte neu  (Abklingen, dann Änderung der Lage)
                        │
                        ▼
              Regeln wählen ein Profil  (erstes passendes gewinnt)
                        │
           Profil gewechselt? ── nein → nichts
                        │ ja
                        ▼
              Hinweis (directive) an das Modell
              – sofort im Tool-Ergebnis (lage_hinweis)
              – in jedem weiteren Turn über den Hook pre_llm_call
```

Das Modell entscheidet nur, **welche Lage** gerade ist. Der Code entscheidet, **wie sich der Agent deshalb verhält**. So bleibt das Verhalten nachvollziehbar und testbar.

### 1.1 Die fünf Hormone

Sie sind für alle Rollen gleich. Nur ihre Grundwerte unterscheiden sich je Agent.

| Hormon | Bedeutung | hoch heißt meist |
| --- | --- | --- |
| `cortisol` | Anspannung, Vorsicht | Ärger, Misstrauen → `deeskalation` |
| `dopamin` | Momentum, Nähe zum Ziel | Person will weiter → Abschluss bzw. nächster Schritt |
| `oxytocin` | Beziehung, Wärme | Vertrauen oder Bedarf an Geduld → Wärme-Profil |
| `adrenalin` | Dringlichkeit, Zeitdruck | keine Zeit → `tempo` |
| `gaba` | Zurückhaltung, Gespräch beenden | will aufhören → `beenden` |

Werte liegen immer zwischen 0 und 1.

### 1.2 Lagen (`[situations.*]`)

Eine Lage ist das, was das Modell meldet, zum Beispiel `frust`, `zeitdruck` oder `geloest`. Jede Lage hat:
- `text`: wann das Modell sie melden soll. Diesen Text sieht das Modell als Erklärung der Lage.
- `deltas`: Änderung je Hormon bei Stärke `mittel`.

Die Stärke (`intensity`) ist ein Faktor: `niedrig` 0,5, `mittel` 1,0, `hoch` 1,5.

Zwei Sonderlagen gibt es in jedem Profil:
- `schlechte_nachricht`: setzt feste Werte und sofort das Profil `anteilnahme`. Sie gilt auch nach `beenden` (`overrides_terminal = true`). Das heißt: Todesfall, Unfall, schwere Krankheit. Ausdrücklich **nicht** gemeint sind schlechte Geschäftszahlen.
- `endgueltiges_nein`: setzt `gaba = 1` und sofort das Profil `beenden`.

`neutral` hat keine Änderung. Die Werte klingen dabei nur ab.

### 1.3 Rechnung je Meldung

1. **Abklingen:** Jeder Wert rückt um `decay` (Standard 0,3, also 30 %) zum Grundwert zurück.
2. **Änderung:** Die `deltas` der Lage mal Faktor der Stärke kommen dazu.
3. **Begrenzen** auf 0 bis 1.
4. **Profil bestimmen:** Die Regeln werden von oben nach unten geprüft. Das erste Profil, dessen Bedingungen alle passen, gilt. Die letzte Regel hat keine Bedingung: Sie ist Start und Rückfall, meist `standard`.

Beispiel `support_de` (echte Ausgabe von `simulieren`):

```
frust:hoch    standard                 cortisol=0.57 …
frust         deeskalation  → Hinweis  cortisol=0.71 …
geloest       standard      → Hinweis  cortisol=0.41 dopamin=0.75 …
neutral       standard                 cortisol=0.35 dopamin=0.65 …
geloest:hoch  abschluss     → Hinweis  cortisol=0.08 dopamin=1.00 …
```

Das zeigt drei Dinge:
- Ein einzelnes `frust:hoch` reicht noch nicht für `deeskalation` (Schwelle `cortisol >= 0.60`).
- `geloest` bringt `dopamin` auf 0,75. `abschluss` braucht aber zusätzlich `cortisol < 0.40`, deshalb kommt es erst beim zweiten `geloest`.
- Ein Hinweis kommt **nur beim Wechsel** des Profils.

### 1.4 Profile, Regeln und Hinweise

- **Profil** = Verhaltensmodus, zum Beispiel `deeskalation`, `tempo`, `geduld` oder `abschluss`.
- **Regel** (`[[rules]]`) = wann ein Profil gilt, zum Beispiel `cortisol >= 0.60`.
- **Hinweis** (`[directives]`) = Text an das Modell, wie es sich in diesem Profil verhalten soll. Davor steht immer `hint_prefix`, und der neue Hinweis ersetzt alle früheren.
- **Endgültige Profile** (`terminal`, immer `anteilnahme` und `beenden`): Sie bleiben bis zum Gesprächsende. Danach gibt es keine Hinweise mehr. Einzige Ausnahme: `schlechte_nachricht` bricht durch.
- **`max_hints`** (Standard 8): Danach bleibt das Profil stehen. Endgültige Profile kommen trotzdem.

Jede Rolle hat diese Profile: `beenden`, `anteilnahme`, `deeskalation`, `tempo`, `standard`. Dazu kommen ein **Wärme-Profil** und ein **Ziel-Profil**, die je Rolle verschieden sind.

### 1.5 So kommt es in Hermes an

| Weg | Wann | Inhalt |
| --- | --- | --- |
| Tool `update_hormones` (über `ctx.register_tool`) | Modell ruft es auf | Ergebnis `{"notiert": true, "sagen": "nichts"}`; bei Profilwechsel zusätzlich `lage_hinweis` mit dem neuen Hinweis, damit er schon im selben Turn wirkt |
| Hook `pre_llm_call` | einmal je Nutzer-Nachricht | `voice_section` + `backend_section` des Profils (Anleitung zum Melden) und, wenn nicht `standard`, der gültige Hinweis unter `replace_heading` |

Der Hook-Text wird laut Hermes-Doku **flüchtig** an die Nutzer-Nachricht gehängt. Der System-Prompt des Agenten bleibt unverändert. Deshalb wird der gültige Hinweis in jedem Turn neu mitgegeben.

Der Zustand gilt je Gespräch (`conversation_id`, sonst `session_id`) und liegt im Speicher des Hermes-Prozesses, für höchstens 500 Gespräche. Nach einem Neustart beginnt jedes Gespräch wieder bei `standard`.

In Hermes macht **ein** Modell beides: Es schreibt die Antwort und ruft das Tool auf. Anders als bei GPT-Live gibt es kein getrenntes Backend.

---

## 2. Die Rollen: welches eingebaute Profil passt

```bash
cd ~/voice-hormones && PYTHONPATH=src python3 -m voice_hormones liste
```

| Wunsch | Profil | Typische Lagen | Wärme-Profil | Ziel-Profil |
| --- | --- | --- | --- | --- |
| Kundensupport, Hilfe bei Problemen | `support_de` | `problem_klar`, `geloest`, `frust`, `gereizt`, `skepsis` | `geduld` | `abschluss` (Problem gelöst, zusammenfassen) |
| Sales, Telesales | `stepsales_de` (**nicht ändern**, nur als Vorlage kopieren) | `kaufsignal`, `einwand`, `skepsis` | `waerme` | `abschluss` |
| Recruiting, Bewerber | `recruiting_de`, `recruiting_bs` (Bosnisch) | `zusage`, `unsicher`, `einwand` | `ermutigen` | `naechster_schritt` |
| Projekt-Assistent | `projektmanagement_de` | `entscheidung`, `blocker`, `ueberlastung`, `konflikt` | `unterstuetzen` | `festhalten` |
| Social-Media-Betreuung | `social_media_de` | `freigabe`, `kritik`, `markenzweifel` | `waerme` | `freigabe_holen` |

Alle außer `stepsales_de` sind **Entwürfe**.

**Support oder Sales?** Der Unterschied liegt im Ziel:
- **Support** will lösen und beruhigen. Frust soll zu Geduld führen, nicht zu einem Angebot. Das Ziel-Profil fasst zusammen und schließt ab.
- **Sales** will einen nächsten Kaufschritt. Ein Kaufsignal führt zum Abschluss, ein Einwand führt zu Wärme statt Druck. Rabatt ist nie der Einstieg.

Für einen Sales-Bot, der nicht StepSales ist, kopierst du `stepsales_de` in eine eigene Datei, gibst ihr einen neuen Namen und passt die Hinweise an das an, was der Bot wirklich anbieten darf.

---

## 3. Einbau in einen Hermes-Agenten

### 3.1 Installieren (auf dem Rechner, auf dem der Ziel-Hermes läuft)

Ab Version 0.3.1 bringt das Plugin den Code selbst mit (`_vendor/`). Ein Klon des Repos ist nicht mehr nötig.

```bash
hermes -p <profil> plugins install dsactivi-2/voice-hormones/integrations/hermes/voice-hormones-lage --no-enable
hermes -p <profil> plugins list --plain --no-bundled | grep voice-hormones-lage   # Version und pinned@<commit> prüfen
hermes -p <profil> plugins enable voice-hormones-lage
```

Immer eine feste Version (Tag `vX.Y.Z`, ab `v0.3.1`) nehmen. Wie man bei `hermes plugins install` einen Tag festlegt, mit `hermes plugins install --help` nachsehen. Das Repo ist privat: Hermes braucht `GITHUB_TOKEN`/`GH_TOKEN`, eine Anmeldung von `gh` oder Git-Zugangsdaten.

Alternative für Entwicklung: Klon und Symlink nach `~/.hermes/profiles/<profil>/plugins/voice-hormones-lage`. Dann lädt das Plugin ebenfalls den mitgelieferten Code.

### 3.2 Einstellungen je Profil

Die Einstellungen gehören in die `.env` **des Profils**: `~/.hermes/profiles/<profil>/.env`. Das Plugin liest diese Datei selbst. Grund: Laut Hermes-Code (`hermes_cli/env_loader.py`) wird die `.env` eines Profils im Gateway-Betrieb nicht in die Umgebung des Prozesses geladen.

| Variable | Wert |
| --- | --- |
| `VOICE_HORMONES_ENABLED` | `true` schaltet ein; fehlt sie oder steht etwas anderes da: aus |
| `VOICE_HORMONES_PROFILE` | Name eines eingebauten Profils (`support_de`) **oder** Pfad zu einer eigenen TOML-Datei |
| `VOICE_HORMONES_SRC` | **weglassen.** Nur zum Testen eines anderen Code-Stands; zeigt dann auf einen Ordner, der `voice_hormones` enthält |

Vorrang: Werte aus der `.env` des Profils gehen vor Werten aus der Umgebung des Prozesses (z. B. `~/.hermes/.env`). Das Plugin liest aus der `.env` nur diese drei Schlüssel.

Danach Hermes neu starten. Im Log steht dann eine Zeile `voice-hormones-lage: Einstellungen aus <Datei>, an=True, Profil=<profil>`.

**Mehrere Agenten:** Jedes Profil mit eigenem Plugin-Ordner liest seine eigene `.env`. So bekommt jedes Profil sein eigenes Profil und seinen eigenen Schalter. Ein Profil ohne die Werte bleibt aus.

### 3.4 Prüfen, ob es wirkt

1. Ein Gespräch mit `VOICE_HORMONES_ENABLED` nicht gesetzt: Das Tool `update_hormones` darf nicht erscheinen.
2. Ein Gespräch mit `true`: zum Beispiel erst Ärger, dann „jetzt geht's, danke“. Im Log muss `hormone update` stehen, mit Lage und Profil, aber **ohne Grund**.
3. Nichts davon darf der Agent dem Nutzer schreiben: kein „Ich melde die Lage“, kein Hinweistext.

---

## 4. Anpassen: vom Wunsch zur Profil-Datei

### 4.1 Ablauf

1. **Wunsch aufnehmen.** Frag nach, was fehlt:
   - Rolle und Ziel des Bots
   - Sprache und Anrede (du/Sie)
   - Was darf er anbieten: Rückruf, Übergabe an Menschen, Termin, Rabatt?
   - Welche Lagen kommen in seinen Gesprächen wirklich vor?
   - Charakter in drei Worten
2. **Grundprompt des Ziel-Agenten lesen.** Notier, was er darf und was nicht.
3. **Nächstes eingebautes Profil kopieren:**
   ```bash
   cd ~/voice-hormones
   PYTHONPATH=src python3 -m voice_hormones neu support_de ~/hormon-profile/<agent>.toml
   ```
   Profile, die nicht freigegeben sind, gehören nicht ins Repo. Lege sie außerhalb ab, zum Beispiel unter `~/hormon-profile/`, und kennzeichne sie in der ersten Zeile als `ENTWURF, Stand <Datum>`.
4. **In `[meta]` den `name` ändern**, dazu `language`, wenn nötig.
5. **Ändern nach der Tabelle in 4.2.**
6. **Prüfen und simulieren** (4.4).
7. **Test-Szenarien schreiben** (4.5).
8. **Denis vorlegen:** Was wurde geändert und warum, welche Hinweise sind neu. Erst nach seiner Freigabe einschalten.

### 4.2 Welcher Wunsch ändert was

| Wunsch („Ich will so eine Person …“) | Ändern | Wie |
| --- | --- | --- |
| „wärmer, herzlicher“ | Grundwert `oxytocin` | z. B. 0,40 → 0,50; Wärme-Profil wird schneller erreicht |
| „ruhiger, gelassener, nicht so schnell nervös“ | Grundwert `cortisol` runter, ggf. Schwelle `deeskalation` | Grundwert 0,20 → 0,15; `deeskalation` erst bei 0,65 statt 0,60 |
| „schneller auf den Punkt, effizient“ | Hinweis `tempo` und `standard`; ggf. `adrenalin`-Schwelle senken | z. B. `tempo` ab 0,45 statt 0,50 |
| „drängt nie, lässt Leute in Ruhe“ | Grundwert `gaba` höher, Hinweise ohne Nachhaken; `beenden` früher | `gaba` 0,10 → 0,20; Regel `beenden` z. B. ab 0,70 |
| „zielstrebig, will Abschluss bzw. Lösung“ | Ziel-Profil früher | Schwelle `dopamin` im Ziel-Profil senken, z. B. 0,70 → 0,60 |
| „geduldig wie ein Lehrer“ | Hinweis des Wärme-Profils | kleine Schritte, nachfragen, nicht wiederholen müssen lassen |
| „neue Situation erkennen“ (z. B. Reklamation, Kündigungswunsch) | neue Lage | `[situations.<name>]` mit `text` und `deltas` (siehe 4.3) |
| „anders reagieren bei …“ | Hinweis des Profils, das dort erreicht wird | `[directives]` |
| andere Sprache | alle Texte | `text` der Lagen, `[directives]`, `hint_prefix`, `[texts]`; Schlüssel (`zeitdruck`, `tempo`) bleiben |
| Chat statt Telefon | `[texts]` | siehe 4.6 |

**Wichtigste Regel beim Charakter:** Ein Grundwert muss **unter** jeder Schwelle bleiben, die mit `>=` oder `>` auf ihn prüft, und **über** jeder, die mit `<` prüft. Sonst gilt das Profil schon nach der ersten Meldung und für immer.
Beispiel: `oxytocin` mit Grundwert 0,70 bei `geduld` ab 0,65. Dann ist der Bot nach der ersten Meldung dauerhaft in `geduld` und kommt nie zurück zu `standard`. Ein Abstand von mindestens 0,10 ist sinnvoll; das ist eine Erfahrungsregel, nicht gemessen.

Ändere immer nur **eine** Sache, dann simulieren. So siehst du, was sie bewirkt.

### 4.3 Neue Lage richtig bauen

```toml
[situations.reklamation]
text = "will Geld zurück oder Ware zurückgeben"
deltas = { cortisol = 0.20, dopamin = -0.10 }
```

- **`text`:** Wann die Lage gilt, beschrieben am Gesagten, nicht an Gefühlen. Kurz. Die Lage darf sich nicht mit einer anderen überschneiden. Sonst würfelt das Modell.
- **`deltas`:** Welche Profile soll die Lage näher bringen? Orientiere dich an ähnlichen Lagen im Profil. Beispiel `support_de`: `gereizt` hat `cortisol` +0,40; vom Grundwert 0,20 aus reicht eine Meldung bei Stärke `mittel` allein für `deeskalation` (Schwelle 0,60). 0,10 bis 0,25 schiebt nur.
- **Nicht nötig:** Die Lage im Prompt erwähnen. `{situations}` in `backend_section` setzt die Liste automatisch ein.
- Neue **Profile** brauchen eine Regel **und** einen Hinweis. Das prüft `pruefen`.
- Nicht ändern: die Sonderlagen `schlechte_nachricht` und `endgueltiges_nein` und die endgültigen Profile. Nur ihre Texte übersetzen.

### 4.4 Hinweise schreiben

- Ein Hinweis sagt **was zu tun ist**, in zwei bis vier kurzen Sätzen. Nicht: wie sich die Person fühlt.
- **Nur, was der Grundprompt erlaubt.** Darf der Bot keine Rückrufe anbieten, schreib „Biete an, später weiterzumachen“ statt „Biete einen Rückruf an“.
- Höchstens etwa 1 500 Zeichen.
- `anteilnahme` und `beenden` enden mit „Dieser Hinweis bleibt bis zum Ende des Gesprächs.“
- `standard` holt den Agenten zurück zum Grundprompt.
- Kein Hinweis darf Pflichtregeln des Grundprompts aufheben. `voice_section` sagt ausdrücklich, dass sie immer gelten.

Prüfen:

```bash
cd ~/voice-hormones
PYTHONPATH=src python3 -m voice_hormones pruefen ~/hormon-profile/<agent>.toml
PYTHONPATH=src python3 -m voice_hormones tabellen ~/hormon-profile/<agent>.toml
PYTHONPATH=src python3 -m voice_hormones simulieren ~/hormon-profile/<agent>.toml gereizt gereizt:hoch neutral vertrauen geloest:hoch
```

Mindestens diese Verläufe simulieren:
1. Ärger (ein- oder zweimal) → `deeskalation`
2. Zeitdruck → `tempo`
3. schlechte Nachricht → `anteilnahme`, danach keine Hinweise mehr
4. endgültiges Nein → `beenden`
5. guter Verlauf → Ziel-Profil
6. nur `neutral` → bleibt `standard`

### 4.5 Test-Szenarien

Lege für den Agenten eine Datei im Format von `benchmark/szenarien/support_de.json` an, mit erfundenen Sätzen. Mindestens je Lage ein Fall, dazu:
- `gegenprobe`: nichts ändert sich, das Modell soll nichts melden
- `falle`: klingt schlimm, ist aber geschäftlich, zum Beispiel „Die Zahlen sind katastrophal“; das ist nicht `schlechte_nachricht`
- Ironie: „Na super, schon wieder kaputt“ ist `frust`, kein Ende

### 4.6 Chat statt Telefon

Die eingebauten Profile sind für Stimme geschrieben: „sprichst du nie aus“, „Stimme“, „Rückruf“. Für einen Text-Bot in Hermes passt du in `[texts]` an:
- `voice_section`: „schreibst du nie“ statt „sprichst du nie aus“. Und „melde sie mit `update_hormones`“, weil in Hermes dasselbe Modell meldet und antwortet.
- `backend_section`: „Schließ nicht aus der Stimme“ wird zu „Schließ nicht aus Emojis oder Satzzeichen allein“. Der Platzhalter `{situations}` muss bleiben.
- In den Hinweisen „Rückruf“ durch das ersetzen, was der Bot kann, zum Beispiel „später weiterschreiben“ oder „Ticket anlegen“, wenn der Grundprompt das erlaubt.
- Im Text erkennt das Modell die Lage nur aus Worten. Das ist gröber als am Telefon, deshalb eher mit `mittel` als mit `hoch` rechnen.

---

## 5. Checkliste je Agent

- [ ] Grundprompt des Ziel-Agenten gelesen: erlaubte Aktionen notiert
- [ ] Profil gewählt oder kopiert, `name` geändert, als ENTWURF mit Datum markiert
- [ ] Änderungen einzeln gemacht und simuliert (mindestens die sechs Verläufe aus 4.4)
- [ ] `pruefen` meldet OK
- [ ] Hinweise versprechen nichts, was der Grundprompt nicht erlaubt
- [ ] Für Chat: `[texts]` auf Schreiben umgestellt (4.6)
- [ ] Test-Szenarien geschrieben (erfunden)
- [ ] Denis vorgelegt und freigegeben
- [ ] Plugin verlinkt, `validate` OK, erst **aus** getestet, dann **an**
- [ ] Log geprüft: `hormone update` ohne Grund; nichts davon in den Antworten
- [ ] Stand festgehalten: Commit bzw. Tag von voice-hormones, Profil-Datei, Datum

## 6. Fehler und Grenzen

| Beobachtung | Ursache | Lösung |
| --- | --- | --- |
| Tool erscheint nicht | `VOICE_HORMONES_ENABLED` nicht `true`, kein Profil gesetzt, Toolset `voice_hormones` nicht in `platform_toolsets`, oder Hermes nicht neu gestartet | Profil-`.env` und `hermes -p <profil> tools list` prüfen, neu starten; Log: „voice-hormones off“ bzw. „no profile set“ |
| `skill_view` fehlt, Skills aus dem Plugin nicht ladbar | Toolset `skills` im Profil aus | `hermes -p <profil> tools enable --platform cli skills` (und je Plattform, z. B. `telegram`) |
| Warnung „Paket voice_hormones nicht gefunden, Plugin bleibt aus“ | Plugin älter als 0.3.1 oder `VOICE_HORMONES_SRC` zeigt auf einen falschen Ordner | auf `v0.3.1` oder neuer aktualisieren; `VOICE_HORMONES_SRC` entfernen |
| Werte in der Profil-`.env`, trotzdem aus | Plugin älter als 0.3.1, oder Plugin liegt nicht unter `<profil>/plugins/` | aktualisieren; Logzeile „Einstellungen aus …“ prüfen |
| Bot bleibt dauerhaft in einem Profil | Grundwert über der Schwelle | 4.2, wichtigste Regel |
| Bot schreibt den Hinweis oder „Lage gemeldet“ in den Chat | `voice_section` nicht auf Chat angepasst | 4.6 |
| Nach Neustart ist alles wieder `standard` | Zustand nur im Speicher | ist so gewollt |
| Hinweise kommen nicht mehr | `max_hints` erreicht oder endgültiges Profil | ist so gewollt; nur `schlechte_nachricht` bricht durch |

Nicht geprüft: das Plugin in einem laufenden Hermes; ob `pre_llm_call` immer die `conversation_id` mitgibt (sonst nimmt der Code die `session_id`).
