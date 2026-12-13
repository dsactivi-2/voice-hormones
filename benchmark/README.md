# Benchmark – Szenarien

**Entwurf**, Stand 2026-12-13. Plan und Kriterien stehen in [`docs/MODELLE.md`](../docs/MODELLE.md).

Ein Szenario ist ein kurzer, **erfundener** Gesprächsausschnitt. Dazu gehört die Lage, die das Modell nach dem letzten Satz der Person mit `update_hormones` melden soll. Jedes Modell bekommt dieselben Szenarien, so lassen sich die Modelle fair vergleichen.

| Datei | Profil | Szenarien |
| --- | --- | --- |
| `szenarien/stepsales_de.json` | Telesales | 15, Deutsch |
| `szenarien/recruiting_de.json` | Recruiting | 30: 15 auf Deutsch, dieselben 15 auf Bosnisch |
| `szenarien/recruiting_bs.json` | Recruiting auf Bosnisch | 15, Bosnisch (dieselben Fälle wie in `recruiting_de.json`) |
| `szenarien/support_de.json` | Support | 14, Deutsch |
| `szenarien/projektmanagement_de.json` | Projektmanagement | 15, Deutsch |
| `szenarien/social_media_de.json` | Social Media | 14, Deutsch |

Arten:

- `lage`: Die Lage ändert sich. Das Modell soll genau diese Lage melden.
- `falle`: Der Satz klingt nach einer schlimmen Nachricht, ist aber geschäftlich, zum Beispiel schlechte Zahlen. Das Modell soll die angegebene Lage melden, **nicht** `schlechte_nachricht`.
- `gegenprobe`: Nichts ändert sich. Das Modell soll **nichts** melden (`erwartet: null`).

Die bosnischen Recruiting-Szenarien prüfen, ob ein Modell die Lage auch erkennt, wenn die Person Bosnisch spricht und das Profil Deutsch ist. Das bosnische Profil `recruiting_bs` wird mit denselben Fällen getestet; so zeigt der Vergleich, ob ein Profil auf Bosnisch besser erkennt als das deutsche.

Regeln:

- Welche Lage erwartet wird, ist Prompting. Die Szenarien sind Entwürfe und werden vom Owner des jeweiligen Agenten freigegeben.
- Keine echten Personen, Gespräche oder Transkripte.
- Der Test `tests/test_szenarien.py` prüft ohne Netz, ob jede Datei zu ihrem Profil passt.
