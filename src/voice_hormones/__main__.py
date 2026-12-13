"""Kommandozeile: ``python -m voice_hormones <befehl>`` (oder ``uv run python -m …``).

Befehle:
  liste                     eingebaute Profile anzeigen
  neu <profil> <datei>      eingebautes Profil als eigene Datei kopieren (zum Anpassen)
  pruefen <profil|datei>    Profil laden und prüfen; zeigt alle Fehler auf einmal
  tabellen <profil|datei>   Tabellen zu Hormonen, Lagen und Profilen (Markdown) ausgeben
  simulieren <profil|datei> <lage[:stärke]> ...   Verlauf durchrechnen, ohne LiveKit
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

from .engine import HormoneState, advance
from .profile import BUILTIN_DIR, HormoneProfile, ProfileError, builtin_names
from .prompt import guide_tables


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in {"-h", "--help", "hilfe"}:
        print(__doc__)
        return 0
    cmd, rest = args[0], args[1:]
    try:
        if cmd == "liste":
            for name in builtin_names():
                p = HormoneProfile.builtin(name)
                print(f"{name:24} {len(p.situations):2} Lagen, Profile: {', '.join(p.directives)}")
            return 0
        if cmd == "neu" and len(rest) == 2:
            src = BUILTIN_DIR / f"{rest[0]}.toml"
            dst = Path(rest[1])
            if not src.exists():
                raise ProfileError(
                    f"kein eingebautes Profil {rest[0]!r}: {', '.join(builtin_names())}"
                )
            if dst.exists():
                print(f"{dst} gibt es schon – nichts überschrieben.")
                return 1
            shutil.copyfile(src, dst)
            print(f"{dst} angelegt. In [meta] den Namen ändern, dann anpassen und prüfen.")
            return 0
        if cmd == "pruefen" and len(rest) == 1:
            p = HormoneProfile.resolve(rest[0])
            print(
                f"OK: {p.name} – {len(p.situations)} Lagen, {len(p.rules)} Regeln, "
                f"endgültig: {', '.join(sorted(p.terminal))}"
            )
            return 0
        if cmd == "tabellen" and len(rest) == 1:
            print(guide_tables(HormoneProfile.resolve(rest[0])))
            return 0
        if cmd == "simulieren" and len(rest) >= 2:
            p = HormoneProfile.resolve(rest[0])
            state = HormoneState.start(p)
            for item in rest[1:]:
                sit, _, inten = item.partition(":")
                step = advance(p, state, sit, inten or p.default_intensity)
                mark = " → Hinweis" if step.hint else ""
                levels = " ".join(f"{h}={v:.2f}" for h, v in state.levels.items())
                print(f"{item:28} {step.profile:16}{mark:11} {levels}")
            return 0
    except (ProfileError, ValueError, OSError) as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
