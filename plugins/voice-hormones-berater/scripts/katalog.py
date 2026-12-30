"""Erzeugt den Katalog der Hormone, Lagen und Regeln aus den eingebauten Profilen des Pakets.

Aufruf: python3 scripts/katalog.py <Pfad zum Klon von voice-hormones> > skills/voice-hormones-dosierung/references/katalog.md
Braucht nur Python ab 3.11, kein installiertes Paket.
"""

from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

repo = Path(sys.argv[1])
profiles = sorted((repo / "src/voice_hormones/profiles").glob("*.toml"))
commit = subprocess.run(
    ["git", "-C", str(repo), "rev-parse", "--short", "HEAD"], capture_output=True, text=True
).stdout.strip()
version = tomllib.loads((repo / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]


def num(x: float, sign: bool = False) -> str:
    return (f"{x:+.2f}" if sign else f"{x:.2f}").replace(".", ",")


out = [
    "# Katalog: Hormone, Lagen und Regeln der eingebauten Profile",
    "",
    f"Erzeugt mit `scripts/katalog.py` aus voice-hormones {version} (Commit {commit}). Nicht von Hand ändern.",
    "Das Paket-Repo geht vor, wenn es erreichbar ist.",
    "",
    "## Inhalt",
    "",
    *[f"- `{p.stem}`" for p in profiles],
    "",
]
for path in profiles:
    d = tomllib.loads(path.read_text(encoding="utf-8"))
    hs = list(d["hormones"])
    out += [f"## `{path.stem}`", "", f"Abklingen `decay` {num(d['meta']['decay'])}, höchstens {d['meta']['max_hints']} Hinweise.", ""]
    out += ["| Hormon | Bedeutung | Grundwert |", "|---|---|---|"]
    out += [f"| `{h}` | {d['hormones'][h]['meaning']} | {num(d['hormones'][h]['baseline'])} |" for h in hs]
    out += ["", "| Lage | Wann melden | " + " | ".join(hs) + " | fest |", "|---|---|" + "---|" * (len(hs) + 1)]
    for name, s in d["situations"].items():
        deltas, fixed = s.get("deltas", {}), s.get("set", {})
        cells = ["=" + num(fixed[h]) if h in fixed else (num(deltas[h], True) if h in deltas else "–") for h in hs]
        out.append(f"| `{name}` | {s['text']} | " + " | ".join(cells) + f" | {s.get('force_profile', '–')} |")
    out += ["", "| Profil (Reihenfolge) | Bedingung | Hinweis beginnt mit |", "|---|---|---|"]
    for r in d["rules"]:
        cond = " und ".join(f"{h} {op} {num(v)}" for h, op, v in r["when"]) or "sonst"
        out.append(f"| `{r['profile']}` | {cond} | {d['directives'][r['profile']][:70]}… |")
    extra = [p for p in d["directives"] if p not in {r["profile"] for r in d["rules"]}]
    if extra:
        out.append("")
        out.append("Nur über eine Sonderlage erreichbar: " + ", ".join(f"`{p}`" for p in extra) + ".")
    out.append("")
print("\n".join(out))
