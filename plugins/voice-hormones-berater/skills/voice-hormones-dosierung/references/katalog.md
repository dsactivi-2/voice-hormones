# Katalog: Hormone, Lagen und Regeln der eingebauten Profile

Erzeugt mit `scripts/katalog.py` aus voice-hormones 0.3.1 (Commit 3f9d3ba). Nicht von Hand ändern.
Das Paket-Repo geht vor, wenn es erreichbar ist.

## Inhalt

- `projektmanagement_de`
- `recruiting_bs`
- `recruiting_de`
- `social_media_de`
- `stepsales_de`
- `support_de`

## `projektmanagement_de`

Abklingen `decay` 0,30, höchstens 8 Hinweise.

| Hormon | Bedeutung | Grundwert |
|---|---|---|
| `cortisol` | Anspannung, Vorsicht | 0,20 |
| `dopamin` | Momentum, Nähe zum Ziel | 0,40 |
| `oxytocin` | Beziehung, Wärme | 0,40 |
| `adrenalin` | Dringlichkeit, Zeitdruck | 0,20 |
| `gaba` | Zurückhaltung, Gespräch beenden | 0,10 |

| Lage | Wann melden | cortisol | dopamin | oxytocin | adrenalin | gaba | fest |
|---|---|---|---|---|---|---|---|
| `neutral` | normales Gespräch, keine besondere Lage (Werte klingen ab) | – | – | – | – | – | – |
| `fortschritt` | berichtet Erledigtes oder einen guten Stand | -0,10 | +0,20 | +0,05 | – | – | – |
| `entscheidung` | ist bereit, etwas festzulegen: Termin, Zuständigkeit, Umfang | -0,10 | +0,35 | – | – | – | – |
| `deadline` | Termin drängt, will es kurz | +0,05 | – | – | +0,45 | – | – |
| `blocker` | kommt nicht weiter, wartet auf jemanden oder etwas | +0,15 | -0,10 | – | – | – | – |
| `ueberlastung` | zu viel auf dem Tisch, erschöpft, gestresst | +0,15 | -0,10 | +0,25 | – | – | – |
| `konflikt` | verärgert über andere oder die Planung, macht Vorwürfe | +0,40 | -0,20 | -0,10 | – | – | – |
| `unklarheit` | versteht Ziel, Aufgabe oder Zuständigkeit nicht | +0,20 | – | – | – | – | – |
| `vertrauen` | freundlich, offen, erzählt von sich | -0,15 | – | +0,30 | – | – | – |
| `ablehnung` | will jetzt nicht darüber sprechen, aber nicht endgültig | +0,10 | -0,20 | – | – | +0,25 | – |
| `schlechte_nachricht` | nennt ein echtes Unglück: Todesfall, Unfall, schwere Krankheit, Notfall (nicht: geschäftliche Probleme) | =0,30 | =0,00 | =0,90 | =0,00 | =0,90 | anteilnahme |
| `endgueltiges_nein` | will das Gespräch beenden | – | – | – | – | =1,00 | beenden |

| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |
|---|---|---|
| `beenden` | gaba >= 0,80 | Die Person möchte das Gespräch nicht weiterführen. Nicht nachhaken, ni… |
| `deeskalation` | cortisol >= 0,60 | Die Person ist verärgert oder gestresst. Sprich ruhiger, erkenne es ku… |
| `tempo` | adrenalin >= 0,50 | Der Termin drängt. Kläre nur das Nötigste: was bis wann, wer ist zustä… |
| `festhalten` | dopamin >= 0,70 und cortisol < 0,40 | Die Person ist bereit zu entscheiden. Fasse die Entscheidung in einem … |
| `unterstuetzen` | oxytocin >= 0,65 | Gute Basis oder Überlastung. Etwas wärmer, frag, was am meisten hilft,… |
| `standard` | sonst | Normale Lage. Sprich wieder wie im Grundprompt beschrieben und führe d… |

Nur über eine Sonderlage erreichbar: `anteilnahme`.

## `recruiting_bs`

Abklingen `decay` 0,30, höchstens 8 Hinweise.

| Hormon | Bedeutung | Grundwert |
|---|---|---|
| `cortisol` | Anspannung, Vorsicht | 0,20 |
| `dopamin` | Momentum, Nähe zum Ziel | 0,40 |
| `oxytocin` | Beziehung, Wärme | 0,40 |
| `adrenalin` | Dringlichkeit, Zeitdruck | 0,20 |
| `gaba` | Zurückhaltung, Gespräch beenden | 0,10 |

| Lage | Wann melden | cortisol | dopamin | oxytocin | adrenalin | gaba | fest |
|---|---|---|---|---|---|---|---|
| `neutral` | normalan razgovor, nema posebne situacije (vrijednosti se smiruju) | – | – | – | – | – | – |
| `interesse` | pita o poslu, plati, radnom vremenu, smještaju ili početku | -0,10 | +0,20 | +0,05 | – | – | – |
| `zusage` | želi se prijaviti, poslati dokumente ili dogovoriti termin | -0,10 | +0,35 | – | – | – | – |
| `zeitdruck` | nema vremena, na poslu je, želi kratko | +0,05 | – | – | +0,45 | – | – |
| `unsicher` | sumnja: jezik, porodica, selidba, ne vjeruje da može | +0,10 | – | +0,25 | – | – | – |
| `einwand` | konkretan prigovor: plata, udaljenost, radno vrijeme, već ima nešto drugo | +0,15 | -0,10 | – | – | – | – |
| `ablehnung` | kaže „trenutno me ne zanima“, ali ne konačno | +0,10 | -0,20 | – | – | +0,25 | – |
| `gereizt` | ljut, prigovara, ironičan, stalno prekida | +0,40 | -0,20 | -0,10 | – | – | – |
| `skepsis` | nepovjerljiv: da li je ovo AI, odakle broj, da li je posao stvaran, šta se dešava s podacima | +0,20 | – | -0,05 | – | – | – |
| `vertrauen` | ljubazan, ličan, smije se, priča o sebi | -0,15 | – | +0,30 | – | – | – |
| `schlechte_nachricht` | spominje stvarnu nesreću: smrt, nesreću, tešku bolest, hitan slučaj (ne: poslovne probleme) | =0,30 | =0,00 | =0,90 | =0,00 | =0,90 | anteilnahme |
| `endgueltiges_nein` | konačno ne želi dalje razgovarati ili kaže „ne zovite me više“ | – | – | – | – | =1,00 | beenden |

| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |
|---|---|---|
| `beenden` | gaba >= 0,80 | Osoba ne želi nastaviti razgovor. Ne insistiraj, ništa više ne nudi, l… |
| `deeskalation` | cortisol >= 0,60 | Osoba je ljuta ili nepovjerljiva. Govori mirnije i sporije, kratko pri… |
| `tempo` | adrenalin >= 0,50 | Osoba ima malo vremena. Reci suštinu u jednoj rečenici i ponudi povrat… |
| `naechster_schritt` | dopamin >= 0,70 und cortisol < 0,40 | Osoba želi dalje. Budi konkretna i dogovori tačno jedan sljedeći korak… |
| `ermutigen` | oxytocin >= 0,65 | Dobra osnova za razgovor ili nesigurnost. Budi malo toplija, ozbiljno … |
| `standard` | sonst | Normalna situacija. Govori ponovo kako je opisano u osnovnom promptu i… |

Nur über eine Sonderlage erreichbar: `anteilnahme`.

## `recruiting_de`

Abklingen `decay` 0,30, höchstens 8 Hinweise.

| Hormon | Bedeutung | Grundwert |
|---|---|---|
| `cortisol` | Anspannung, Vorsicht | 0,20 |
| `dopamin` | Momentum, Nähe zum Ziel | 0,40 |
| `oxytocin` | Beziehung, Wärme | 0,40 |
| `adrenalin` | Dringlichkeit, Zeitdruck | 0,20 |
| `gaba` | Zurückhaltung, Gespräch beenden | 0,10 |

| Lage | Wann melden | cortisol | dopamin | oxytocin | adrenalin | gaba | fest |
|---|---|---|---|---|---|---|---|
| `neutral` | normales Gespräch, keine besondere Lage (Werte klingen ab) | – | – | – | – | – | – |
| `interesse` | fragt nach Stelle, Lohn, Arbeitszeit, Unterkunft oder Start | -0,10 | +0,20 | +0,05 | – | – | – |
| `zusage` | will sich bewerben, Unterlagen schicken oder einen Termin | -0,10 | +0,35 | – | – | – | – |
| `zeitdruck` | hat keine Zeit, ist bei der Arbeit, will es kurz | +0,05 | – | – | +0,45 | – | – |
| `unsicher` | zweifelt: Sprache, Familie, Umzug, traut es sich nicht zu | +0,10 | – | +0,25 | – | – | – |
| `einwand` | sachlicher Einwand: Lohn, Entfernung, Arbeitszeit, hat schon etwas anderes | +0,15 | -0,10 | – | – | – | – |
| `ablehnung` | sagt „kein Interesse gerade“, aber nicht endgültig | +0,10 | -0,20 | – | – | +0,25 | – |
| `gereizt` | verärgert, macht Vorwürfe, ironisch, unterbricht wiederholt | +0,40 | -0,20 | -0,10 | – | – | – |
| `skepsis` | misstrauisch: ob KI, woher die Nummer, ob die Stelle echt ist, was mit den Daten passiert | +0,20 | – | -0,05 | – | – | – |
| `vertrauen` | freundlich, persönlich, lacht, erzählt von sich | -0,15 | – | +0,30 | – | – | – |
| `schlechte_nachricht` | nennt ein echtes Unglück: Todesfall, Unfall, schwere Krankheit, Notfall (nicht: geschäftliche Probleme) | =0,30 | =0,00 | =0,90 | =0,00 | =0,90 | anteilnahme |
| `endgueltiges_nein` | will endgültig nicht weitersprechen oder sagt „nicht mehr anrufen“ | – | – | – | – | =1,00 | beenden |

| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |
|---|---|---|
| `beenden` | gaba >= 0,80 | Die Person möchte das Gespräch nicht weiterführen. Nicht nachhaken, ni… |
| `deeskalation` | cortisol >= 0,60 | Die Person ist verärgert oder misstrauisch. Sprich ruhiger und langsam… |
| `tempo` | adrenalin >= 0,50 | Die Person hat wenig Zeit. Sag den Kern in einem Satz und biete einen … |
| `naechster_schritt` | dopamin >= 0,70 und cortisol < 0,40 | Die Person will weiter. Werde konkret und vereinbare genau einen nächs… |
| `ermutigen` | oxytocin >= 0,65 | Gute Gesprächsbasis oder Unsicherheit. Etwas wärmer, nimm die Zweifel … |
| `standard` | sonst | Normale Lage. Sprich wieder wie im Grundprompt beschrieben und führe d… |

Nur über eine Sonderlage erreichbar: `anteilnahme`.

## `social_media_de`

Abklingen `decay` 0,30, höchstens 8 Hinweise.

| Hormon | Bedeutung | Grundwert |
|---|---|---|
| `cortisol` | Anspannung, Vorsicht | 0,20 |
| `dopamin` | Momentum, Nähe zum Ziel | 0,40 |
| `oxytocin` | Beziehung, Wärme | 0,40 |
| `adrenalin` | Dringlichkeit, Zeitdruck | 0,20 |
| `gaba` | Zurückhaltung, Gespräch beenden | 0,10 |

| Lage | Wann melden | cortisol | dopamin | oxytocin | adrenalin | gaba | fest |
|---|---|---|---|---|---|---|---|
| `neutral` | normales Gespräch, keine besondere Lage (Werte klingen ab) | – | – | – | – | – | – |
| `begeistert` | freut sich über eine Idee oder ein Ergebnis | -0,10 | +0,20 | +0,05 | – | – | – |
| `freigabe` | will einen Beitrag oder Plan freigeben oder fragt nach dem nächsten Schritt | -0,10 | +0,35 | – | – | – | – |
| `zeitdruck` | Beitrag muss schnell raus, hat keine Zeit | +0,05 | – | – | +0,45 | – | – |
| `kritik` | sachliche Kritik an Text, Bild, Ton oder Zahlen | +0,15 | -0,10 | – | – | – | – |
| `markenzweifel` | unsicher, ob es zur Marke passt oder Ärger auslösen kann | +0,20 | – | -0,05 | – | – | – |
| `gereizt` | verärgert, macht Vorwürfe, unterbricht wiederholt | +0,40 | -0,20 | -0,10 | – | – | – |
| `vertrauen` | freundlich, persönlich, lacht | -0,15 | – | +0,30 | – | – | – |
| `ablehnung` | will gerade nicht weitermachen, aber nicht endgültig | +0,10 | -0,20 | – | – | +0,25 | – |
| `schlechte_nachricht` | nennt ein echtes Unglück: Todesfall, Unfall, schwere Krankheit, Notfall (nicht: geschäftliche Probleme) | =0,30 | =0,00 | =0,90 | =0,00 | =0,90 | anteilnahme |
| `endgueltiges_nein` | will das Gespräch beenden | – | – | – | – | =1,00 | beenden |

| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |
|---|---|---|
| `beenden` | gaba >= 0,80 | Die Person möchte das Gespräch nicht weiterführen. Nicht nachhaken, ni… |
| `deeskalation` | cortisol >= 0,60 | Die Person ist verärgert oder besorgt. Sprich ruhiger, nimm die Sorge … |
| `tempo` | adrenalin >= 0,50 | Es eilt. Nenne die eine Entscheidung, die jetzt nötig ist, und hol sie… |
| `freigabe_holen` | dopamin >= 0,70 und cortisol < 0,40 | Die Person ist bereit. Fasse zusammen, was genau veröffentlicht wird, … |
| `waerme` | oxytocin >= 0,65 | Gute Gesprächsbasis. Etwas wärmer und persönlicher, greif Gesagtes auf… |
| `standard` | sonst | Normale Lage. Sprich wieder wie im Grundprompt beschrieben und führe d… |

Nur über eine Sonderlage erreichbar: `anteilnahme`.

## `stepsales_de`

Abklingen `decay` 0,30, höchstens 8 Hinweise.

| Hormon | Bedeutung | Grundwert |
|---|---|---|
| `cortisol` | Anspannung, Vorsicht | 0,20 |
| `dopamin` | Momentum, Abschlussnähe | 0,40 |
| `oxytocin` | Beziehung, Wärme | 0,40 |
| `adrenalin` | Dringlichkeit, Zeitdruck | 0,20 |
| `gaba` | Zurückhaltung, Gespräch beenden | 0,10 |

| Lage | Wann melden | cortisol | dopamin | oxytocin | adrenalin | gaba | fest |
|---|---|---|---|---|---|---|---|
| `neutral` | normales Gespräch, keine besondere Lage (Werte klingen ab) | – | – | – | – | – | – |
| `interesse` | Person fragt nach oder erzählt vom eigenen Bedarf | -0,10 | +0,20 | +0,05 | – | – | – |
| `kaufsignal` | fragt nach Preis, Laufzeit, Ablauf oder Start, oder sagt zu | -0,10 | +0,35 | – | – | – | – |
| `zeitdruck` | hat keine Zeit, will es kurz, ist gleich weg | +0,05 | – | – | +0,45 | – | – |
| `einwand` | sachlicher Einwand: Preis, anderer Anbieter, Zeitpunkt, Zuständigkeit | +0,15 | -0,10 | – | – | – | – |
| `ablehnung` | wimmelt ab oder sagt „kein Bedarf“, aber nicht endgültig | +0,10 | -0,20 | – | – | +0,25 | – |
| `gereizt` | verärgert, macht Vorwürfe, ironisch, unterbricht wiederholt | +0,40 | -0,20 | -0,10 | – | – | – |
| `skepsis` | misstrauisch: fragt, ob KI, woher die Nummer, was mit den Daten passiert | +0,20 | – | -0,05 | – | – | – |
| `vertrauen` | freundlich, persönlich, lacht, erzählt etwas von sich | -0,15 | – | +0,30 | – | – | – |
| `schlechte_nachricht` | nennt ein echtes Unglück: Todesfall, Unfall, schwere Krankheit, Notfall (nicht: schlechte Geschäftszahlen) | =0,30 | =0,00 | =0,90 | =0,00 | =0,90 | anteilnahme |
| `endgueltiges_nein` | endgültig kein Interesse oder „nicht mehr anrufen“ | – | – | – | – | =1,00 | beenden |

| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |
|---|---|---|
| `beenden` | gaba >= 0,80 | Die Person möchte das Gespräch nicht. Nicht weiter verkaufen, nicht na… |
| `deeskalation` | cortisol >= 0,60 | Die Person ist verärgert oder misstrauisch. Sprich ruhiger und langsam… |
| `tempo` | adrenalin >= 0,50 | Die Person hat wenig Zeit. Sag den Kern in einem Satz und biete einen … |
| `abschluss` | dopamin >= 0,70 und cortisol < 0,40 | Die Person ist interessiert. Werde konkret und führe zu genau einem nä… |
| `waerme` | oxytocin >= 0,65 | Gute Gesprächsbasis. Etwas wärmer und persönlicher, nimm Bezug auf das… |
| `standard` | sonst | Normale Lage. Sprich wieder wie im Abschnitt „Stimme und Sprechweise“ … |

Nur über eine Sonderlage erreichbar: `anteilnahme`.

## `support_de`

Abklingen `decay` 0,30, höchstens 8 Hinweise.

| Hormon | Bedeutung | Grundwert |
|---|---|---|
| `cortisol` | Anspannung, Vorsicht | 0,20 |
| `dopamin` | Momentum, Nähe zum Ziel | 0,40 |
| `oxytocin` | Beziehung, Wärme | 0,40 |
| `adrenalin` | Dringlichkeit, Zeitdruck | 0,20 |
| `gaba` | Zurückhaltung, Gespräch beenden | 0,10 |

| Lage | Wann melden | cortisol | dopamin | oxytocin | adrenalin | gaba | fest |
|---|---|---|---|---|---|---|---|
| `neutral` | normales Gespräch, keine besondere Lage (Werte klingen ab) | – | – | – | – | – | – |
| `problem_klar` | das Problem ist beschrieben, die Person arbeitet mit | -0,05 | +0,20 | – | – | – | – |
| `geloest` | bestätigt, dass es jetzt geht, oder bedankt sich | -0,15 | +0,35 | – | – | – | – |
| `zeitdruck` | hat keine Zeit, braucht sofort eine Lösung | +0,05 | – | – | +0,45 | – | – |
| `frust` | genervt, weil es schon länger nicht geht oder schon oft gemeldet wurde | +0,25 | – | +0,10 | – | – | – |
| `gereizt` | verärgert, macht Vorwürfe, droht mit Kündigung, unterbricht wiederholt | +0,40 | -0,20 | -0,10 | – | – | – |
| `skepsis` | misstrauisch: ob KI, ob die Lösung stimmt, was mit den Daten passiert | +0,20 | – | -0,05 | – | – | – |
| `vertrauen` | freundlich, geduldig, lacht | -0,15 | – | +0,30 | – | – | – |
| `ablehnung` | will gerade nicht weitermachen, aber nicht endgültig | +0,10 | -0,20 | – | – | +0,25 | – |
| `schlechte_nachricht` | nennt ein echtes Unglück: Todesfall, Unfall, schwere Krankheit, Notfall (nicht: geschäftliche Probleme) | =0,30 | =0,00 | =0,90 | =0,00 | =0,90 | anteilnahme |
| `endgueltiges_nein` | will endgültig nicht weitersprechen oder sagt „nicht mehr anrufen“ | – | – | – | – | =1,00 | beenden |

| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |
|---|---|---|
| `beenden` | gaba >= 0,80 | Die Person möchte das Gespräch nicht weiterführen. Nicht nachhaken, ni… |
| `deeskalation` | cortisol >= 0,60 | Die Person ist verärgert. Sprich ruhiger, entschuldige dich einmal kur… |
| `tempo` | adrenalin >= 0,50 | Die Person hat wenig Zeit. Nenne den einen nächsten Schritt zur Lösung… |
| `abschluss` | dopamin >= 0,70 und cortisol < 0,40 | Das Problem ist gelöst oder fast gelöst. Fasse in einem Satz zusammen,… |
| `geduld` | oxytocin >= 0,65 | Gute Gesprächsbasis oder Frust. Erkläre in kleinen Schritten und frag … |
| `standard` | sonst | Normale Lage. Sprich wieder wie im Grundprompt beschrieben und führe d… |

Nur über eine Sonderlage erreichbar: `anteilnahme`.

