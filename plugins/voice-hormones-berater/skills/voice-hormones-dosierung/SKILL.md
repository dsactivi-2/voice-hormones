---
name: voice-hormones-dosierung
description: Wählt und dosiert Hormone und Lagen eines voice-hormones-Profils – welche Lagen und welche der fünf Hormone ein Einsatzfall braucht, wie ein nicht benötigtes Hormon sauber auf null gesetzt wird, welche Grundwerte, Deltas und Schwellen passen, was bei „zu kalt“, „zu pushy“ oder „zu nervös“ zu ändern ist und wie der Hormon-Regler und der Forschungs-Katalog dazu passen. Verwenden bei „welche Hormone braucht der Agent“, „welche Lagen braucht der Agent“, „Hormon auf null setzen“, „Grundwert einstellen“, „der Agent wirkt zu …“ oder „weiteres Hormon ergänzen“, auch ohne das Wort Skill.
---

# Hormone auswählen und dosieren

Dieser Skill sagt, **welche Werte** in ein voice-hormones-Profil gehören und warum. Das Eintragen macht `voice-hormones-profil`, die Hinweis-Texte `voice-hormones-anweisungen`, den Einbau `voice-hormones-einbau` (LiveKit) oder `voice-hormones-hermes` (Hermes). Den Gesamtablauf beschreibt `hormon-berater-anleitung`.

Maßgeblich ist das Paket im Repo `dsactivi-2/voice-hormones` (`docs/PROFIL.md`, `src/voice_hormones/engine.py`). Ist es erreichbar, geht es diesem Skill vor. Stand dieses Skills: Paket v0.3.1.

**Nachschlagen:** [`references/katalog.md`](references/katalog.md) enthält für alle sechs eingebauten Profile die Hormone mit Grundwert, jede Lage mit ihren Deltas und die Regeln mit Schwellen. Lies den Abschnitt des Ausgangsprofils, bevor du Zahlen nennst. [`references/forschung.md`](references/forschung.md) fasst die arXiv-Recherche zusammen: was die fünf Werte bedeuten, welche Eigenheiten die Rechnung hat und in welcher Reihenfolge ein Fehler eingegrenzt wird. Lies sie bei jeder Beschwerde über das Verhalten und bei jedem Wunsch nach mehr Hormonen oder anderer Dynamik.

Beide Nachschlagedateien liegen im Ordner `references/` neben dieser Datei. Liefert das Werkzeug, mit dem der Skill geladen wurde, sie nicht aus (so `skill_view` in Hermes bei Plugin-Skills), lies sie als Datei aus dem Plugin-Ordner. Alle Angaben des Katalogs gibt auch `python -m voice_hormones tabellen <profil>` im Klon des Pakets aus.

## So rechnet das Paket

Jede Empfehlung muss in diese Mechanik passen, sonst hat sie keine Wirkung:

- **Fünf Hormone**, Werte 0 bis 1: `cortisol`, `dopamin`, `oxytocin`, `adrenalin`, `gaba`.
- **Grundwert** (`baseline`) je Hormon: dorthin fällt der Wert zurück. Er ist der Regler für den Charakter.
- **Lagen** (`[situations.*]`): Das Modell meldet eine Lage, deren `deltas` verschieben die Werte, mal Faktor der Stärke (niedrig 0,5, mittel 1,0, hoch 1,5).
- **Abklingen** (`decay`, Standard 0,3): Vor jeder Meldung rücken alle Werte um 30 % zum Grundwert zurück. Es gibt einen Wert für alle Hormone, nicht je Hormon.
- **Regeln** (`[[rules]]`): Schwellen auf den Werten bestimmen das Profil (`deeskalation`, `tempo`, …). Die erste passende Regel gilt.
- **Hinweis** (`[directives]`): Wechselt das Profil, bekommt die Agentin den Hinweis dazu.

Ein Profil hat damit zwei Arten von Stellgrößen: die **fünf Hormone** (in allen Rollen gleich) und die **Lagen** (je Rolle verschieden, bei `stepsales_de` elf). Die Anpassung an einen Einsatzfall läuft zuerst über die Lagen, dann über die Hormone.

Daraus folgt: **Ein Hormon wirkt nur über eine Regel.** Ein Wert, auf den keine Regel prüft, ändert am Gespräch nichts. Und die Hormone beeinflussen sich im Paket nicht gegenseitig; ein Zusammenhang wie „Vertrauen senkt Anspannung“ steht als Delta in der Lage (`vertrauen` hat `cortisol = -0.15`).

## Schritt 1: Einsatzfall analysieren – erst Lagen, dann Hormone

### Lagen

Frag, was die Gesprächspartner in diesem Einsatzfall typischerweise sagen, und gleiche das mit den Lagen des Ausgangsprofils ab (`references/katalog.md`):

- **Behalten:** jede Lage, die im Einsatzfall vorkommt.
- **Streichen:** Lagen, die nie vorkommen, etwa `kaufsignal` bei einem reinen Auskunfts-Bot. Weniger Lagen heißt weniger Verwechslung beim Melden. Geprüft: Eine gestrichene Lage kann danach nicht mehr gemeldet werden, `pruefen` bleibt OK.
- **Ergänzen:** Situationen, die fehlen, etwa `reklamation`. Eine neue Lage braucht einen `text`, der am Gesagten hängt und sich mit keiner anderen Lage überschneidet, und `deltas` nach dem Vorbild einer ähnlichen Lage. Geprüft: `reklamation` mit `cortisol = 0.30, dopamin = -0.10` führt bei Stärke mittel zu keinem Wechsel, bei hoch zu `deeskalation`.
- **Nie anfassen:** `neutral` (ohne sie meldet `pruefen` einen Fehler), `schlechte_nachricht` und `endgueltiges_nein`.

Wird eine Lage gestrichen oder ergänzt, die Aufzählung in `voice_section` mit anpassen; `backend_section` setzt die Liste über `{situations}` selbst ein.

### Hormone

Alle fünf Hormone bleiben **immer im Profil stehen**, in jedem Einsatzfall. Ein nicht benötigtes Hormon wird auf null gesetzt (Schritt 2), nicht gelöscht. So bleibt jedes Profil gleich aufgebaut, und das Hormon lässt sich später wieder einschalten, indem Grundwert und Deltas zurückkommen.

| Hormon | Führt zu Profil | Einordnung | Auf null setzen, wenn … |
|---|---|---|---|
| `cortisol` | `deeskalation` (ab 0,60) | Pflicht | nie: schützt bei Ärger und Misstrauen |
| `gaba` | `beenden` (ab 0,80) | Pflicht | nie: trägt Rückzug und „nicht mehr anrufen“ |
| `dopamin` | Ziel-Profil, z. B. `abschluss` (ab 0,70 und `cortisol` unter 0,40) | Wahl | der Agent kein Ziel verfolgt, etwa reine Auskunft oder Terminbestätigung |
| `oxytocin` | Wärme-Profil, z. B. `waerme`, `geduld` (ab 0,65) | Wahl | ein wärmerer Ton nie gewünscht ist |
| `adrenalin` | `tempo` (ab 0,50) | Wahl | es kein Kurz-Profil geben soll, etwa im Chat ohne Zeitdruck |

Für Telefon-Agenten im Vertrieb, Recruiting und Support sind alle fünf sinnvoll; dafür sind die eingebauten Profile gebaut. Die Schwellen oben gelten für die eingebauten Profile, im konkreten Profil nachlesen.

Die Auswahl ist ein Vorschlag an den Owner, mit einem Satz Begründung je abgeschaltetem Hormon.

## Schritt 2: Ein Hormon auf null setzen

Nur den Grundwert auf 0 zu setzen reicht nicht: Die Deltas der Lagen heben den Wert weiter an, und die Regel greift trotzdem. Geprüft an einer Kopie von `stepsales_de`: Mit `adrenalin` Grundwert 0,00 und unveränderten Deltas führt `zeitdruck:hoch` weiter zu `tempo` (Wert 0,68).

So ist das Hormon wirklich aus:

1. In einer **Kopie** des Profils arbeiten (`neu <profil> <datei>`), nie in `stepsales_de`.
2. `[hormones.<name>] baseline = 0.00` setzen.
3. Das Hormon aus den `deltas` **aller** Lagen streichen.
4. Die `set`-Zeilen der Sonderlagen `schlechte_nachricht` und `endgueltiges_nein` **nicht** anfassen. Dort darf das Hormon stehen bleiben.
5. Regel und Hinweis des zugehörigen Profils dürfen bleiben; die Regel wird nie erreicht. Wer aufräumen will, entfernt Regel und Hinweis gemeinsam.
6. `pruefen` muss OK melden. Mit `simulieren` die Lage durchspielen, die das Hormon früher ausgelöst hat: Der Wert bleibt bei 0,00, das Profil wechselt nicht.

Den Block `[hormones.<name>]` nicht löschen: Das verlangt Eingriffe in die `set`-Zeilen der Sonderlagen und in die Regeln, also in geschützte Bausteine, und das Profil weicht dann im Aufbau von allen anderen ab.

**Wieder einschalten:** Grundwert und Deltas aus dem Ausgangsprofil zurückholen (`references/katalog.md`), dann `simulieren`.

## Schritt 3: Grundwerte, Deltas, Schwellen

Alle eingebauten Profile starten gleich: `cortisol` 0,20, `dopamin` 0,40, `oxytocin` 0,40, `adrenalin` 0,20, `gaba` 0,10. Der Charakter entsteht durch kleine Abweichungen davon.

Rechnung für die erste Meldung: `Wert = Grundwert + Delta × Faktor`. Beispiel `stepsales_de`: `dopamin` 0,40 plus `kaufsignal` 0,35 ergibt 0,75 und damit `abschluss`; `interesse` (0,20) ergibt 0,60 und reicht allein nicht.

Grenzen:

- **Abstand zur Schwelle:** Ein Grundwert bleibt mindestens 0,10 unter jeder Schwelle, die mit `>=` auf ihn prüft, sonst sitzt der Agent dauerhaft in diesem Profil. Bei den eingebauten Schwellen heißt das: `cortisol` höchstens 0,50, `adrenalin` 0,40, `dopamin` 0,60, `oxytocin` 0,55, `gaba` 0,70. Das ist eine Erfahrungsregel, nicht gemessen.
- **Kopplung beachten:** Das Ziel-Profil verlangt `cortisol` unter 0,40. Ein `cortisol`-Grundwert ab 0,40 erschwert es: Erreichbar bleibt es dann nur über Lagen, die `cortisol` selbst senken. Geprüft an `stepsales_de`: Mit Grundwert 0,40 führt `kaufsignal` (`cortisol` −0,10) weiter zu `abschluss`.
- **Schritte:** Grundwerte um 0,05 bis 0,10 ändern, Deltas um 0,05 bis 0,10. Ein Delta von 0,10 bis 0,25 schiebt nur, ab etwa 0,40 löst eine einzelne Meldung das Profil aus.
- **Eine Änderung, dann `simulieren`.**

## Schritt 4: Anpassen nach Symptom

**Erst eingrenzen, dann drehen.** Ein falsches Verhalten hat vier mögliche Ursachen, und nur eine davon sind die Werte:

1. **Erkennen:** Das Modell meldet die falsche Lage, die falsche Stärke oder gar nicht. → Texte der Lagen, `voice-hormones-anweisungen`.
2. **Rechnen:** Die richtige Meldung führt zum falschen Profil. → Grundwerte, Deltas, Schwellen, diese Tabelle.
3. **Zustellen:** Der Hinweis kommt nicht, doppelt oder zu spät an. → Einbau.
4. **Wirken:** Der Hinweis kommt an, die Antwort folgt ihm nicht. → Hinweis-Text, `voice-hormones-anweisungen`.

Stufe 2 lässt sich sofort klären: die Lagen, die im Gespräch gemeldet wurden oder hätten gemeldet werden sollen, in `simulieren` geben. Stimmt das Profil dort, liegt es nicht an den Werten. Die Recherche empfiehlt ausdrücklich, zuerst zu prüfen, ob der richtige Hinweis wirkt, bevor Werte geändert werden (`references/forschung.md`).

Die Zahlen gelten für `stepsales_de` und sind dort mit der Engine nachgerechnet. In einem anderen Profil vor dem Vorschlag mit `simulieren` prüfen, ob die Änderung die Schwelle wirklich überschreitet oder unterschreitet: Eine Schwelle, die genau auf dem erreichten Wert liegt, ändert nichts.

| „Der Agent …“ | Änderung im Profil |
|---|---|
| wirkt kalt, abfertigend | `oxytocin` Grundwert 0,40 → 0,50, dann reicht schon schwach gezeigtes Vertrauen für das Wärme-Profil; Hinweis des Wärme-Profils prüfen |
| drängt, wirkt pushy | Schwelle `dopamin` im Ziel-Profil 0,70 → 0,80 (0,75 ändert nichts, `kaufsignal` erreicht genau 0,75), oder Delta von `kaufsignal` senken; Hinweis des Ziel-Profils entschärfen |
| ist zu passiv, greift Gelegenheiten nicht auf | Schwelle `dopamin` 0,70 → 0,60, oder `dopamin` Grundwert 0,40 → 0,50 |
| wird zu schnell knapp | Schwelle `adrenalin` 0,50 → 0,70, dann löst erst deutlicher Zeitdruck `tempo` aus (0,55 ändert nichts, `zeitdruck` erreicht 0,65), oder Delta von `zeitdruck` senken |
| wird zu schnell defensiv | `cortisol` Grundwert 0,20 → 0,15, oder `deeskalation` erst ab 0,65 |
| reagiert auf Ärger zu spät | bei Stärke mittel löst `gereizt` schon aus (0,60). Soll auch schwach gezeigter Ärger reichen: `deeskalation` ab 0,40. Nebenwirkung: Dann löst auch `skepsis` bei mittel aus. Sonst den `text` der Lage `gereizt` schärfen |
| gibt nicht auf, hakt nach | `gaba` Grundwert 0,10 → 0,20, `beenden` ab 0,70 |
| bleibt zu lange in einer Lage | zuerst prüfen, ob nach dem Ende der Lage überhaupt gemeldet wird: Abgeklungen wird nur bei einer Meldung, und eine einzelne `neutral`-Meldung reicht oft nicht. Dann `decay` 0,3 → 0,4 (wirkt auf alle Hormone) |
| springt zu oft hin und her | zuerst doppelte Meldungen ausschließen. Dann `decay` senken. Nach acht Hinweisen (`max_hints`) wechselt das Profil nicht mehr |
| verhält sich im richtigen Profil falsch | kein Wert, sondern der Hinweis: `voice-hormones-anweisungen` |

Erst klären, ob das falsche **Profil** gilt (Werte ändern) oder das richtige Profil den falschen **Ton** hat (Hinweis ändern). `simulieren` zeigt, welches Profil eine Folge von Lagen erreicht.

## Weitere Hormone aus dem Forschungs-Katalog

Das Sheet „Hormon-Katalog voice-hormones“ führt 31 Substanzen aus 27 Papern, davon Serotonin (Geduld) und Noradrenalin (Fokus) als weitere Kandidaten. Im Paket sind sie nicht enthalten. Technisch nimmt das Profil-Format beliebige Hormon-Namen an; ein neues Hormon braucht aber alles Folgende, sonst bleibt es wirkungslos:

1. `[hormones.<name>]` mit `meaning` und `baseline`,
2. Deltas in den Lagen, die es bewegen sollen,
3. den Eintrag in der `set`-Zeile von `schlechte_nachricht`, damit die Sonderlage es festlegt,
4. eine Regel mit Schwelle und einem neuen Profil,
5. einen Hinweis für dieses Profil,
6. Szenarien, die zeigen, dass das neue Profil erreicht und wieder verlassen wird.

Die arXiv-Recherche empfiehlt, die fünf Werte vorerst zu behalten: Für sie gibt es keine direkte Validierung, für zusätzliche erst recht nicht (`references/forschung.md`).

Vorher prüfen, ob ein vorhandenes Hormon das Gewünschte schon trägt: „mehr Geduld“ ist meist das Wärme-Profil mit anderem Hinweis, „mehr Fokus“ das Profil `tempo`. Laut `docs/PROFIL.md` sind die fünf Hormone für alle Rollen gleich; ein sechstes ist eine Entscheidung des Owners und gehört als Vorschlag mit Begründung vorgelegt, nicht eingebaut.

## Der Hormon-Regler

Das Artefakt „Hormon-Regler“ zeigt das **Forschungsmodell**: zehn Hormone auf einer Skala von 0 bis 100, mit Wechselwirkungen (Serotonin dämpft Dopamin, Oxytocin puffert Cortisol), die das Paket nicht rechnet. Er eignet sich, um einen gewünschten Charakter in Worte zu fassen. Er sagt nicht vorher, was das Paket tut; dafür ist `simulieren` da.

Übertragen:

| Regler | Paket | Hinweis |
|---|---|---|
| Dopamin, Cortisol, Oxytocin, Adrenalin | gleichnamiges Hormon | Reglerwert geteilt durch 100 ist nur ein Anhalt; danach die Grenzen aus Schritt 3 anwenden |
| Serotonin (Geduld) | kein Hormon | über das Wärme-Profil und seinen Hinweis, oder `gaba` leicht anheben |
| Noradrenalin (Fokus, Kürze) | kein Hormon | über `adrenalin` und den Hinweis `tempo` |
| Testosteron, Vasopressin (Durchsetzung) | kein Hormon | über Schwelle und Hinweis des Ziel-Profils |
| Endorphin, Acetylcholin | kein Hormon | nicht übertragen |
| „Wirksam“-Werte des Reglers | – | nicht ins Profil übernehmen |

Reglerwerte über 60 nie eins zu eins als Grundwert eintragen: `cortisol` 0,60 oder `oxytocin` 0,70 lägen auf oder über der Schwelle.

## Ergebnis einer Dosierung

Als **ENTWURF mit Datum** vorlegen, nichts eintragen ohne Freigabe:

```
Ausgangsprofil: support_de
Lagen:          gestrichen –; ergänzt –
Aktive Hormone: cortisol, gaba, dopamin, oxytocin
Auf null:       adrenalin (Chat-Bot, kein Zeitdruck-Profil gewünscht)
Grundwerte:     oxytocin 0.40 → 0.50 (schneller geduldig)
Schwellen:      unverändert
Deltas:         unverändert
Erwartung:      deutlicher Frust führt zu geduld; „zeitdruck“ löst kein tempo mehr aus
Prüfung:        pruefen OK; simulieren frust:hoch zeitdruck:hoch geloest
                → geduld, standard, abschluss; adrenalin bleibt 0.00
```

Wirkrichtungen aus dem Katalog sind aus Papern belegt. Die Zahlen hier sind Ausgangswerte aus dem Paket und Erfahrungsregeln; gemessen ist nur, was `simulieren` und die Szenarien zeigen.
