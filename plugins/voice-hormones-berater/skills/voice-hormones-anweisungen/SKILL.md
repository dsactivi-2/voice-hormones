---
name: voice-hormones-anweisungen
description: Schreibt und prüft die Anweisungen rund um voice-hormones – Lage-Hinweise je Profil, Beschreibung der Lagen, Prompt-Abschnitte für Stimme und Backend, Anpassung des Grundprompts und die Projektanweisungen (AGENTS.md, CLAUDE.md) im Agenten-Repo. Verwenden, wenn Hinweise, Lagen oder Prompts für die Gesprächslage geschrieben, übersetzt oder verbessert werden.
---

# voice-hormones: Anweisungen schreiben

voice-hormones wirkt nur über Text: Das Modell liest, wann es eine Lage meldet, und die Agentin liest, wie sie danach sprechen soll. Dieser Skill sagt, wie diese Texte aussehen müssen, damit sie zuverlässig wirken.

Grundlagen im Paket-Repo `dsactivi-2/voice-hormones`: `docs/PROFIL.md` (Format), `docs/EINBAU.md` (wo die Prompt-Abschnitte landen). Die Struktur des Profils richtest du mit dem Skill `voice-hormones-profil` ein. Erreicht der Agent das falsche Profil, liegt es an Werten, Deltas oder Schwellen und nicht am Text; dafür ist `voice-hormones-dosierung` da.

## Regeln

- **Alles hier ist Prompting.** Texte als **Entwurf** liefern; der Owner des Agenten entscheidet und gibt frei.
- **Pflichtregeln des Agenten gehen vor.** Ein Hinweis darf nie eine Regel aus dem Grundprompt aushebeln (KI-Offenlegung, keine erfundenen Preise, Datenschutz, „nicht mehr anrufen“).
- **Nichts versprechen lassen, was der Agent nicht darf.** Ein Hinweis nennt keine Preise, Rabatte, Termine oder Fakten.
- **Keine echten Personen oder Gespräche** in Beispielen.

## 1. Lage-Hinweise (`[directives]`)

Ein Hinweis kommt genau dann, wenn das Profil wechselt. Er sagt der Agentin, wie sie **ab jetzt** spricht.

So schreiben:

1. **Erst die Lage in einem Satz:** „Die Person hat wenig Zeit.“
2. **Dann das Verhalten, konkret und hörbar:** „Sag den Kern in einem Satz und biete einen Rückruf mit Tag und Uhrzeit an.“
3. **Dann, was sie lassen soll:** „Keine Erklärungen, keine Zusatzfragen.“
4. Bei endgültigen Profilen (`anteilnahme`, `beenden`): „Dieser Hinweis bleibt bis zum Ende des Gesprächs.“

Grenzen:

- Höchstens etwa 1 500 Zeichen je Hinweis; GPT-Live nimmt höchstens 500 Tokens je Anhang. Kurz ist besser.
- Der `hint_prefix` sagt bereits, dass jeder Hinweis die früheren ersetzt. Das nicht wiederholen, aber auch nicht entfernen: Bei GPT-Live lassen sich angehängte Hinweise nicht löschen.
- `standard` holt die Agentin zurück: „Normale Lage. Sprich wieder wie im Grundprompt beschrieben.“
- `anteilnahme`: kein Sachthema mehr, auch nicht später; kurzes, aufrichtiges Mitgefühl; nicht nach Einzelheiten fragen; nur auf Wunsch einen späteren Kontakt anbieten; freundlich verabschieden.
- `beenden`: nicht nachhaken, nichts anbieten, freundlich verabschieden.

## 2. Beschreibung der Lagen (`[situations.<lage>] text`)

Daraus entscheidet das Modell, welche Lage es meldet. Gute Texte:

- Beschreiben, **was die Person sagt oder tut**, nicht, was sie fühlt: „hat keine Zeit, ist bei der Arbeit, will es kurz“.
- Nennen typische Beispiele mit Doppelpunkt: „sachlicher Einwand: Lohn, Entfernung, Arbeitszeit“.
- Grenzen ähnliche Lagen ab: `ablehnung` „aber nicht endgültig“ gegen `endgueltiges_nein`; `schlechte_nachricht` „(nicht: geschäftliche Probleme)“.
- Sind kurz: eine Zeile.

## 3. Prompt-Abschnitte (`[texts]`)

- `voice_section` hängt das Paket an den Prompt der Agentin (`kit.voice_instructions(...)`). Er sagt: wann sie die Lage melden lässt, dass sie bei einer schlimmen Nachricht sofort mitfühlend reagiert, dass sie immer dem neuesten Hinweis folgt und Hinweise nie ausspricht.
- `backend_section` hängt das Paket an den Prompt des Modells, das die Tools aufruft. Bei GPT-Live ist das das Backend-Modell (`kit.backend_instructions(...)`), sonst derselbe Prompt. Pflicht ist der Platzhalter `{situations}`; dort setzt das Paket die Liste der Lagen ein. Er sagt: nur bei deutlicher Änderung melden, genau eine Lage, im Zweifel `neutral`, nur das Gesagte zählt (nicht die Stimme), danach nichts dazu sagen.
- Beide Abschnitte in der Sprache des Agenten.

## 4. Grundprompt des Agenten anpassen

Der Grundprompt bleibt Sache des Agenten; voice-hormones hängt nur Abschnitte an. Prüfe trotzdem:

- Widerspricht der Grundprompt einem Hinweis? Zum Beispiel „Sprich immer ausführlich“ gegen `tempo`. Dann dem Owner vorschlagen, den Satz weicher zu fassen („in der Regel …“), und die Pflichtregeln ausdrücklich als „gilt immer“ markieren.
- **GPT-Live:** Stimme und Backend haben getrennte Prompts. Der Abschnitt zur Gesprächslage gehört in beide über `voice_instructions` und `backend_instructions`; das Tool sieht nur das Backend. Der Stimm-Prompt beschreibt keine Tools.
- **Kette aus STT, LLM und TTS sowie Gemini 4 Live:** Der Prompt wird bei jedem Hinweis ersetzt (Grundprompt plus Hinweis). Der Grundprompt muss deshalb für sich vollständig sein.

## 5. Projektanweisungen im Agenten-Repo

Wer voice-hormones einbaut, ergänzt die `AGENTS.md` (oder `CLAUDE.md`) des Agenten-Repos um einen kurzen Abschnitt. Vorlage, als Entwurf anpassen:

```markdown
## Gesprächslage (voice-hormones)

- Paket `voice-hormones` in fester Version (`@vX.Y.Z`), Profil: `<profil>`; Owner der Hinweise: <Name>.
- Schalter: `<Quelle>`, Standard aus. Aus heißt aus: kein Tool, Prompt unverändert.
- Profil, Lagen und Hinweise sind Prompting: Änderungen nur mit Freigabe des Owners und Vergleichstest mit denselben Szenarien.
- Der Grund aus `update_hormones` wird nie gespeichert oder geloggt.
- Modell-IDs und SDK-Verhalten live in der LiveKit-Doku prüfen.
```

## 6. Prüfen, bevor du übergibst

- `uv run python -m voice_hormones pruefen <datei>` ist grün.
- `uv run python -m voice_hormones tabellen <datei>` zeigt Lagen und Hinweise lesbar; mit dem Owner durchgehen.
- Szenarien aus dem Skill `voice-hormones-profil` mit und ohne Modul durchspielen, mindestens: Todesfall, Ärger, Zeitdruck, Ironie, schlechte Geschäftszahlen.

## Checkliste

- [ ] Jeder Hinweis: Lage, Verhalten, was zu lassen ist; unter 1 500 Zeichen
- [ ] Kein Hinweis hebelt eine Pflichtregel aus oder verspricht Fakten
- [ ] Lagen beschreiben Gesagtes und grenzen ähnliche Lagen ab
- [ ] `backend_section` enthält `{situations}`
- [ ] Grundprompt auf Widersprüche geprüft; bei GPT-Live beide Prompts
- [ ] Abschnitt in `AGENTS.md`/`CLAUDE.md` des Agenten-Repos
- [ ] Als Entwurf markiert, Freigabe angefragt
