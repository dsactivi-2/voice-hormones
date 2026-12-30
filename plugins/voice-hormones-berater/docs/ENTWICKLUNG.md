# Entwicklung

Regeln für die Arbeit am Repo stehen in [`AGENTS.md`](../AGENTS.md). Hier die Abläufe.

## Prüfen und bauen

```bash
python3 tests/check.py     # Manifeste, Versionen, Frontmatter, Verweise
python3 tests/paket.py ~/voice-hormones   # Abgleich mit dem Paket, braucht einen Klon
bash scripts/pakete.sh     # prüft, dann dist/voice-hormones-berater.plugin und dist/<skill>.skill
```

`tests/check.py` prüft:

- beide Manifeste haben denselben Namen, dieselbe Version und Beschreibung; `plugin.yaml` und der Marktplatz-Eintrag passen dazu,
- `CHANGELOG.md` hat einen Abschnitt für die aktuelle Version,
- jedes Frontmatter besteht aus einzeiligen `key: value`-Zeilen (mehrzeiliges YAML lässt den Upload scheitern),
- der Name im Frontmatter passt zum Ordner bzw. zur Datei,
- jeder im Text genannte Skill oder Agent existiert.

`tests/paket.py` prüft gegen einen Klon des Pakets:

- der Paket-Stand ist der, auf den sich das Plugin bezieht,
- jede Zeile der vier Skills aus dem Paket steht auch hier (ergänzen ist erlaubt, weglassen nicht),
- `references/katalog.md` ist aktuell,
- jedes Rezept aus `voice-hormones-dosierung` liefert mit der Engine das Profil, das im Text steht.

## Prüfungen auf GitHub

`.github/workflows/pruefen.yml` läuft bei jedem Pull Request und bei jedem Stand auf `main`:

| Prüfung | Was sie tut |
|---|---|
| Plugin (Python 3.11) und Plugin (Python 3.13) | `tests/check.py`, Python-Dateien übersetzen, Paket `voice-hormones` am Tag `v0.3.1` holen, `tests/paket.py`, `scripts/pakete.sh` |
| Secrets (gitleaks) | durchsucht die ganze Historie nach Zugangsdaten; gitleaks kommt als feste Version mit Prüfsumme |

- Die Actions sind auf einen Commit festgelegt. Dependabot schlägt monatlich neue Versionen vor.
- Bei einer neuen Paket-Version `PAKET_TAG` im Workflow und `EXPECTED` in `tests/paket.py` zusammen ändern.
- Der Abgleich holt das Paket ohne Anmeldung. Wird `dsactivi-2/voice-hormones` privat, braucht der Workflow ein Token mit Lesezugriff als Secret.
- `pip-audit` gibt es nicht: Dieses Repo hat keine Python-Abhängigkeiten, die es prüfen könnte. Die Abhängigkeiten des Pakets gehören in dessen Repo.

## Eine Zahl in der Dosierung ändern

1. Klon des Pakets bereitstellen, auf dem Stand, der in `AGENTS.md` steht.
2. Kopie des Profils anlegen, Änderung eintragen.
3. Nachrechnen:
   ```bash
   cd ~/voice-hormones
   PYTHONPATH=src python3 -m voice_hormones simulieren /tmp/kopie.toml <lage[:stärke]> …
   ```
4. Vorher und nachher vergleichen. Ändert sich das Profil nicht, ist das Rezept wirkungslos und gehört nicht in den Skill.
5. Den Fall in `tests/paket.py` unter `CASES` eintragen.
6. Ergebnis im PR nennen.

## Neue Version des Pakets übernehmen

1. Paket-Repo auf den neuen Stand bringen.
2. Die vier Skills aus `plugins/voice-hormones/skills/` vergleichen und Änderungen übernehmen. Die hier ergänzten Verweise auf `voice-hormones-dosierung` erhalten.
3. Katalog neu erzeugen:
   ```bash
   python3 scripts/katalog.py ~/voice-hormones > skills/voice-hormones-dosierung/references/katalog.md
   ```
4. `EXPECTED` in `tests/paket.py` auf die neue Version setzen und den Test laufen lassen; er rechnet die Zahlen in `voice-hormones-dosierung` und `references/forschung.md` nach.
5. Stand in `README.md`, `AGENTS.md` und `docs/PRUEFSTAND.md` nachziehen.

## Release

1. Version in `.claude-plugin/plugin.json`, `plugin.json` und `plugin.yaml` gleich setzen.
2. Abschnitt in `CHANGELOG.md`, Stand-Zeile im `README.md`.
3. `python3 tests/paket.py <Klon>`, dann `bash scripts/pakete.sh`.
4. PR auf `main`. Tag `vX.Y.Z` nur mit Freigabe des Owners.
