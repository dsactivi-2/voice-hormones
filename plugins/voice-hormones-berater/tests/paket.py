"""Gleicht das Plugin mit einem Klon des Pakets voice-hormones ab.

Aufruf aus dem Repo-Wurzelordner: python3 tests/paket.py <Pfad zum Klon von voice-hormones>
Braucht Python ab 3.11, kein installiertes Paket und kein LiveKit.

Prüft:
  1. Der Paket-Stand ist der, auf den sich das Plugin bezieht.
  2. Die vier übernommenen Skills enthalten alles aus dem Paket-Repo.
  3. references/katalog.md ist aktuell.
  4. Jede Zahl und jedes Rezept aus voice-hormones-dosierung stimmt mit der Engine.
"""

from __future__ import annotations

import copy
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if len(sys.argv) != 2:
    raise SystemExit(__doc__)
PKG = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(PKG / "src"))

from voice_hormones.engine import HormoneState, advance  # noqa: E402
from voice_hormones.profile import HormoneProfile, ProfileError  # noqa: E402

errors: list[str] = []
checked = 0

# 1 · Stand
EXPECTED = "0.3.1"
version = tomllib.loads((PKG / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
if version != EXPECTED:
    errors.append(f"Paket hat Version {version}, das Plugin bezieht sich auf {EXPECTED}: Skills, Katalog und Zahlen nachziehen")

# 2 · übernommene Skills: jede Zeile des Pakets muss hier stehen (auch als Anfang einer ergänzten Zeile)
REPLACED = {
    # im Paket-Repo steht hier noch die alte Hermes-Installation per Klon und Symlink
    "voice-hormones-einbau/SKILL.md": ("**Hermes-Agent (Nous Research):**",),
}
upstream = PKG / "plugins/voice-hormones/skills"
for path in sorted(upstream.rglob("*.md")):
    rel = path.relative_to(upstream).as_posix()
    ours_path = ROOT / "skills" / rel
    if not ours_path.exists():
        errors.append(f"skills/{rel} fehlt")
        continue
    ours = ours_path.read_text(encoding="utf-8").splitlines()
    for line in path.read_text(encoding="utf-8").splitlines():
        checked += 1
        stem = line.rstrip(".:")
        if not line.strip() or line in ours or any(o.startswith(stem) for o in ours):
            continue
        if line.startswith(REPLACED.get(rel, ())) and REPLACED.get(rel):
            continue
        errors.append(f"skills/{rel}: Zeile aus dem Paket fehlt: {line[:90]}")

# 3 · Katalog
fresh = subprocess.run(
    [sys.executable, str(ROOT / "scripts/katalog.py"), str(PKG)], capture_output=True, text=True
).stdout


def without_stamp(text: str) -> str:
    """Die Zeile mit dem Commit zählt nicht: ein Doku-Commit im Paket ändert den Katalog nicht."""
    return "\n".join(line for line in text.splitlines() if not line.startswith("Erzeugt mit "))


if not fresh.strip():
    errors.append("scripts/katalog.py hat nichts ausgegeben")
elif without_stamp(fresh) != without_stamp(
    (ROOT / "skills/voice-hormones-dosierung/references/katalog.md").read_text(encoding="utf-8")
):
    errors.append("references/katalog.md ist nicht aktuell: mit scripts/katalog.py neu erzeugen")

# 4 · Zahlen der Dosierung
def raw(name: str) -> dict:
    return tomllib.loads((PKG / f"src/voice_hormones/profiles/{name}.toml").read_text(encoding="utf-8"))


def run(data: dict, seq: list[str], change=None) -> tuple[list[str], dict]:
    d = copy.deepcopy(data)
    if change:
        change(d)
    profile = HormoneProfile.from_dict(d)
    state = HormoneState.start(profile)
    out = []
    for item in seq:
        situation, _, intensity = item.partition(":")
        out.append(advance(profile, state, situation, intensity or profile.default_intensity).profile)
    return out, state.levels


def rule(d: dict, name: str) -> dict:
    return next(r for r in d["rules"] if r["profile"] == name)


def threshold(name: str, hormone: str, value: float):
    def change(d: dict) -> None:
        rule(d, name)["when"][0] = [hormone, ">=", value]
    return change


def baseline(hormone: str, value: float):
    def change(d: dict) -> None:
        d["hormones"][hormone]["baseline"] = value
    return change


def off(hormone: str, deltas: bool):
    def change(d: dict) -> None:
        d["hormones"][hormone]["baseline"] = 0.0
        if deltas:
            for s in d["situations"].values():
                s.get("deltas", {}).pop(hormone, None)
    return change


def both(*changes):
    def change(d: dict) -> None:
        for c in changes:
            c(d)
    return change


def drop(*names):
    def change(d: dict) -> None:
        for n in names:
            del d["situations"][n]
    return change


def add_reklamation(d: dict) -> None:
    d["situations"]["reklamation"] = {"text": "will Geld zurück", "deltas": {"cortisol": 0.30, "dopamin": -0.10}}


S, SUP = raw("stepsales_de"), raw("support_de")
CASES = [
    # Schritt 2 · auf null setzen
    ("nur Grundwert 0 reicht nicht", S, ["zeitdruck:hoch"], off("adrenalin", False), ["tempo"]),
    ("Grundwert 0 und Deltas gestrichen", S, ["zeitdruck:hoch"], off("adrenalin", True), ["standard"]),
    # Schritt 3 · Rechnung
    ("kaufsignal reicht für abschluss", S, ["kaufsignal"], None, ["abschluss"]),
    ("interesse allein reicht nicht", S, ["interesse"], None, ["standard"]),
    ("Grundwert auf der Schwelle bleibt hängen", S, ["neutral", "einwand", "neutral"], baseline("oxytocin", 0.65), ["waerme"] * 3),
    ("cortisol 0,40 sperrt abschluss nicht", S, ["kaufsignal"], baseline("cortisol", 0.40), ["abschluss"]),
    # Schritt 4 · Symptome
    ("kalt: oxytocin 0,50, schwaches Vertrauen reicht", S, ["vertrauen:niedrig"], baseline("oxytocin", 0.50), ["waerme"]),
    ("kalt: ohne Änderung reicht es nicht", S, ["vertrauen:niedrig"], None, ["standard"]),
    ("pushy: Schwelle 0,75 ändert nichts", S, ["kaufsignal"], threshold("abschluss", "dopamin", 0.75), ["abschluss"]),
    ("pushy: Schwelle 0,80 wirkt", S, ["kaufsignal"], threshold("abschluss", "dopamin", 0.80), ["standard"]),
    ("passiv: Schwelle 0,60", S, ["interesse"], threshold("abschluss", "dopamin", 0.60), ["abschluss"]),
    ("passiv: Grundwert dopamin 0,50", S, ["interesse"], baseline("dopamin", 0.50), ["abschluss"]),
    ("knapp: Schwelle 0,55 ändert nichts", S, ["zeitdruck"], threshold("tempo", "adrenalin", 0.55), ["tempo"]),
    ("knapp: Schwelle 0,70, mittel", S, ["zeitdruck"], threshold("tempo", "adrenalin", 0.70), ["standard"]),
    ("knapp: Schwelle 0,70, hoch", S, ["zeitdruck:hoch"], threshold("tempo", "adrenalin", 0.70), ["tempo"]),
    ("defensiv: cortisol 0,15", S, ["gereizt"], baseline("cortisol", 0.15), ["standard"]),
    ("defensiv: deeskalation ab 0,65", S, ["gereizt"], threshold("deeskalation", "cortisol", 0.65), ["standard"]),
    ("Ärger: mittel löst schon aus", S, ["gereizt"], None, ["deeskalation"]),
    ("Ärger: Schwelle 0,55 ändert bei niedrig nichts", S, ["gereizt:niedrig"], threshold("deeskalation", "cortisol", 0.55), ["standard"]),
    ("Ärger: Schwelle 0,40 wirkt bei niedrig", S, ["gereizt:niedrig"], threshold("deeskalation", "cortisol", 0.40), ["deeskalation"]),
    ("Ärger: Nebenwirkung skepsis", S, ["skepsis"], threshold("deeskalation", "cortisol", 0.40), ["deeskalation"]),
    ("gibt nicht auf: gaba 0,20, beenden ab 0,70", S, ["ablehnung:hoch", "ablehnung:hoch"], both(baseline("gaba", 0.20), threshold("beenden", "gaba", 0.70)), ["standard", "beenden"]),
    ("gibt nicht auf: ohne Änderung", S, ["ablehnung:hoch", "ablehnung:hoch"], None, ["standard", "standard"]),
    ("bleibt zu lange: decay 0,4", S, ["zeitdruck", "neutral", "neutral"], lambda d: d["meta"].__setitem__("decay", 0.4), ["tempo", "standard", "standard"]),
    # Schritt 1 · Lagen
    ("Lage ergänzt, mittel", S, ["reklamation"], add_reklamation, ["standard"]),
    ("Lage ergänzt, hoch", S, ["reklamation:hoch"], add_reklamation, ["deeskalation"]),
    ("Lage gestrichen, Profil bleibt gültig", S, ["einwand"], drop("skepsis"), ["standard"]),
    # Beispiel „Ergebnis einer Dosierung“
    ("Beispiel support_de", SUP, ["frust:hoch", "zeitdruck:hoch", "geloest"], both(off("adrenalin", True), baseline("oxytocin", 0.50)), ["geduld", "standard", "abschluss"]),
    # references/forschung.md
    ("eine neutral-Meldung reicht nicht", S, ["zeitdruck", "neutral", "neutral"], None, ["tempo", "tempo", "standard"]),
    ("wiederholter Ärger hält an", S, ["gereizt", "neutral", "gereizt", "neutral"], None, ["deeskalation", "standard", "deeskalation", "deeskalation"]),
    ("endgültig bleibt endgültig", S, ["endgueltiges_nein", "kaufsignal", "schlechte_nachricht"], None, ["beenden", "beenden", "anteilnahme"]),
    ("Hinweis-Budget", S, ["zeitdruck", "neutral", "neutral", "neutral"] * 5, None, (["tempo", "tempo", "standard", "standard"] * 4) + ["standard"] * 4),
]
for label, data, seq, change, expected in CASES:
    checked += 1
    got, _ = run(data, seq, change)
    if got != expected:
        errors.append(f"Dosierung · {label}: erwartet {expected}, Engine liefert {got}")

# Werte, die im Text stehen
checked += 3
_, levels = run(S, ["zeitdruck:hoch"], off("adrenalin", False))
if round(levels["adrenalin"], 2) != 0.68:
    errors.append(f"Dosierung · adrenalin nach zeitdruck:hoch mit Grundwert 0: {levels['adrenalin']}, im Text 0,68")
_, levels = run(S, ["zeitdruck:hoch"], off("adrenalin", True))
if levels["adrenalin"] != 0.0:
    errors.append("Dosierung · auf null gesetztes adrenalin bleibt nicht bei 0,00")
try:
    run(S, ["einwand"], drop("neutral"))
    errors.append("Dosierung · Profil ohne neutral wird nicht abgelehnt")
except ProfileError:
    pass

# Grundwerte und Schwellen, die der Skill für alle eingebauten Profile nennt
for path in sorted((PKG / "src/voice_hormones/profiles").glob("*.toml")):
    d = tomllib.loads(path.read_text(encoding="utf-8"))
    checked += 1
    base = {h: v["baseline"] for h, v in d["hormones"].items()}
    if base != {"cortisol": 0.20, "dopamin": 0.40, "oxytocin": 0.40, "adrenalin": 0.20, "gaba": 0.10}:
        errors.append(f"{path.stem}: Grundwerte weichen vom Text ab: {base}")
    thresholds = {(r["profile"] if r["profile"] in {"beenden", "deeskalation", "tempo"} else "x"): r["when"] for r in d["rules"][:3]}
    if thresholds != {"beenden": [["gaba", ">=", 0.8]], "deeskalation": [["cortisol", ">=", 0.6]], "tempo": [["adrenalin", ">=", 0.5]]}:
        errors.append(f"{path.stem}: Schwellen weichen vom Text ab")

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"OK: Plugin passt zu voice-hormones {version} – {checked} Prüfungen, davon {len(CASES)} Rezepte gegen die Engine")
