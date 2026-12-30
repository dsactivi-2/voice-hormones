# Prüfstand

Stand 2026-12-20, Plugin 0.5.2, gegen voice-hormones 0.3.1 (Commit 3f9d3ba). Python 3.13 und 3.11.15, Claude Code 2.1.353, Hermes 0.19.0.

## Geprüft

| Was | Wie | Ergebnis |
|---|---|---|
| Abgleich mit dem Paket | `tests/paket.py`, mit Python 3.13 und 3.11 | OK: 736 Prüfungen. Gegenprobe: eine gelöschte Zeile wird gemeldet |
| Zahlen der Dosierung | 32 Rezepte in `tests/paket.py` gegen die Engine | stimmen, nach fünf Korrekturen (vier in 0.4.0, eine in 0.5.2) |
| Befehle in den Skills | `liste`, `neu`, `pruefen`, `simulieren`, `tabellen` ausgeführt, wie sie dastehen | laufen |
| Ablauf am Stück | Support-Bot im Chat: `neu support_de`, adrenalin auf null, Lage `reklamation` ergänzt, `pruefen`, `simulieren` | `pruefen` OK; `zeitdruck:hoch` bleibt `standard`, `reklamation:hoch` löst `deeskalation` aus |
| Namen in den Skills | jede genannte Funktion, Einstellung und jedes Profil im Paket-Code gesucht | vorhanden; nicht prüfbar war `platform_toolsets` im Guide |
| Hormon auf null | Kopie von `stepsales_de`, drei Varianten | nur Grundwert 0 wirkt nicht; Grundwert 0 plus Deltas gestrichen wirkt |
| 16 Hormon-Blöcke im Profil, 11 auf null | Kopie von `stepsales_de` | `pruefen` OK, Simulation identisch zum Original |
| Rechenbeispiele der Recherche | fünf Folgen aus `docs/forschung/RECHERCHE.md` | stimmen, auch 103 Szenarien mit 21 Gegenproben |
| Tests des Pakets | `uv sync`, dann `pytest`, mit `livekit-agents` | 85 bestanden |
| Manifeste, Frontmatter, Verweise | `tests/check.py` | OK |
| Claude Code | `claude plugin validate .`; Marktplatz aus lokalem Klon hinzugefügt, Plugin installiert | besteht mit Hinweis (kein Icon); installiert und eingeschaltet |
| Hermes: dieses Plugin | in leerer Umgebung aus lokalem Klon installiert und eingeschaltet; Skills über Hermes' eigenen Lader abgefragt | sechs Skills angemeldet, `skill_view` lädt sie. Vor 0.5.2 lud Hermes keinen einzigen |
| Hermes: Befehle der Doku | `plugins install`, `plugins list`, `tools enable --platform cli skills`; Installation von `voice-hormones-lage` aus dem Paket-Repo | laufen |

## Nicht geprüft

| Was | Warum | Risiko |
|---|---|---|
| Installation in Claude Desktop | von der Bau-Umgebung aus nicht erreichbar | Upload könnte an einer Regel scheitern, die `claude plugin validate` und `tests/check.py` nicht kennen |
| Installation über die GitHub-Adresse | Repo liegt noch nicht auf GitHub | gering; lokal derselbe Weg |
| Ein Modell, das die Skills benutzt | kein Gespräch geführt, weder in Claude noch in Hermes | ob der Berater die Skills im richtigen Moment lädt, ist nicht gemessen |
| Codex | kein Marktplatz-Eintrag, nicht ausprobiert | unbekannt |
| Wirkung im Gespräch | keine Telefonate, keine Live-Tests | Simulation zeigt das Profil, nicht den Klang |
| Die 31 Paper selbst | nicht neu gelesen; Grundlage ist die Verifikation vom 14.12.2026 | Fehler der Verifikation würden übernommen |
| Abstandsregel 0,10 zur Schwelle | Erfahrungsregel aus dem Paket-Guide | nicht gemessen |

## Bekannte Abweichungen

- Hermes 0.19.0 liefert Nachschlagedateien eines Plugin-Skills nicht über `skill_view` aus. Der Agent liest `references/katalog.md` und `references/forschung.md` als Datei (`docs/INSTALLATION.md`).
- Hermes 0.19.0 hat keinen Befehl `hermes plugins validate`. Der Guide aus dem Paket-Repo nennt in seiner Abschluss-Liste „`validate` OK“; gemeint sein kann nur `pruefen` des Profils.
- Der Hormon-Regler zeigt ein anderes Modell als das Paket (siehe `docs/ENTSCHEIDUNGEN.md`, E7).
- Das Repo `dsactivi-2/voice-hormones` ist öffentlich lesbar; seine Doku nennt es privat.

Zusätzlicher Abgleich für Plugin 0.5.3 mit voice-hormones 0.3.1: Strukturprüfung und 736 Paketprüfungen einschließlich 32 Dosierungsrezepten erfolgreich.
