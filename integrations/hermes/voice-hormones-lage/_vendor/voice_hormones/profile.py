"""Profil: alles, was je Agent verschieden ist (Lagen, Werte, Regeln, Hinweise, Sprache).

Ein Profil wird aus einer TOML-Datei geladen (``HormoneProfile.load``) oder als ``dict``
übergeben (``HormoneProfile.from_dict``). Das Format steht in ``docs/PROFIL.md``; eine
eingebaute Profile liegen in ``voice_hormones/profiles/`` (``HormoneProfile.builtin``).
"""

from __future__ import annotations

import operator
import tomllib
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

_OPS: dict[str, Callable[[float, float], bool]] = {
    ">=": operator.ge,
    ">": operator.gt,
    "<=": operator.le,
    "<": operator.lt,
}
_OP_TEXT = {">=": "≥", ">": ">", "<=": "≤", "<": "<"}


BUILTIN_DIR = Path(__file__).resolve().parent / "profiles"


def builtin_names() -> list[str]:
    """Namen der eingebauten Profile (Dateien in ``voice_hormones/profiles``)."""
    return sorted(p.stem for p in BUILTIN_DIR.glob("*.toml"))


class ProfileError(ValueError):
    """Das Profil ist unvollständig oder widersprüchlich."""


def _dec(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


@dataclass(frozen=True)
class Condition:
    hormone: str
    op: str
    value: float

    def check(self, levels: Mapping[str, float]) -> bool:
        return _OPS[self.op](levels[self.hormone], self.value)

    def text(self) -> str:
        return f"{self.hormone} {_OP_TEXT[self.op]} {_dec(self.value)}"


@dataclass(frozen=True)
class Rule:
    """Ein Profil gilt, wenn alle Bedingungen passen. Leere Liste = passt immer."""

    profile: str
    when: tuple[Condition, ...]
    text: str = ""

    def check(self, levels: Mapping[str, float]) -> bool:
        return all(c.check(levels) for c in self.when)

    def condition_text(self) -> str:
        if self.text:
            return self.text
        return " und ".join(c.text() for c in self.when) or "sonst"


@dataclass(frozen=True)
class Situation:
    name: str
    text: str
    deltas: Mapping[str, float] = field(default_factory=dict)
    # feste Werte; überschreiben die genannten Hormone, unabhängig von Stärke und Vorgeschichte
    set_levels: Mapping[str, float] = field(default_factory=dict)
    # Profil, das diese Lage sofort setzt (statt es aus den Werten zu bestimmen)
    force_profile: str | None = None
    # darf auch ein endgültiges Profil ablösen (z. B. Anteilnahme nach „beenden“)
    overrides_terminal: bool = False


@dataclass(frozen=True)
class HormoneProfile:
    name: str
    language: str
    hormones: tuple[str, ...]
    meaning: Mapping[str, str]
    baseline: Mapping[str, float]
    decay: float
    intensities: Mapping[str, float]
    default_intensity: str
    neutral: str
    situations: Mapping[str, Situation]
    rules: tuple[Rule, ...]
    terminal: frozenset[str]
    directives: Mapping[str, str]
    hint_prefix: str
    max_hints: int
    voice_section: str
    backend_section: str
    tool_name: str = "update_hormones"
    tool_description: str = "Meldet die aktuelle Gesprächslage."
    arg_situation: str = "Die eine Lage, die das zuletzt Gesagte am besten beschreibt."
    arg_intensity: str = "Wie deutlich die Person es zeigt."
    arg_reason: str = "Ein kurzer Satz, woran du die Lage erkennst. Wird nicht gespeichert."
    ack: Mapping[str, Any] = field(default_factory=lambda: {"notiert": True, "sagen": "nichts"})
    pending_key: str = "lage_hinweis"
    replace_heading: str = "# Aktueller Lage-Hinweis"

    # ---------------------------------------------------------------- laden

    @classmethod
    def load(cls, path: str | Path) -> HormoneProfile:
        with open(path, "rb") as f:
            return cls.from_dict(tomllib.load(f))

    @classmethod
    def builtin(cls, name: str) -> HormoneProfile:
        """Eingebautes Profil, z. B. ``"recruiting_de"``. Liste: ``builtin_names()``."""
        return cls.load(BUILTIN_DIR / f"{name}.toml")

    @classmethod
    def resolve(cls, ref: str | Path | HormoneProfile) -> HormoneProfile:
        """Profil aus Objekt, Pfad zu einer TOML-Datei oder Name eines eingebauten Profils."""
        if isinstance(ref, HormoneProfile):
            return ref
        path = Path(ref)
        if path.suffix == ".toml" or path.exists():
            return cls.load(path)
        if str(ref) in builtin_names():
            return cls.builtin(str(ref))
        raise ProfileError(
            f"Profil {ref!r} nicht gefunden: weder Datei noch eingebautes Profil "
            f"({', '.join(builtin_names())})"
        )

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> HormoneProfile:
        try:
            meta = data["meta"]
            hormones_raw = data["hormones"]
            texts = data["texts"]
        except KeyError as exc:
            raise ProfileError(f"Abschnitt fehlt: [{exc.args[0]}]") from exc

        hormones = tuple(hormones_raw)
        situations: dict[str, Situation] = {}
        for name, raw in data.get("situations", {}).items():
            situations[name] = Situation(
                name=name,
                text=str(raw.get("text", "")),
                deltas={k: float(v) for k, v in raw.get("deltas", {}).items()},
                set_levels={k: float(v) for k, v in raw.get("set", {}).items()},
                force_profile=raw.get("force_profile"),
                overrides_terminal=bool(raw.get("overrides_terminal", False)),
            )
        rules = tuple(
            Rule(
                profile=str(r["profile"]),
                when=tuple(Condition(str(h), str(op), float(v)) for h, op, v in r.get("when", [])),
                text=str(r.get("text", "")),
            )
            for r in data.get("rules", [])
        )
        profile = cls(
            name=str(meta["name"]),
            language=str(meta.get("language", "")),
            hormones=hormones,
            meaning={h: str(hormones_raw[h].get("meaning", "")) for h in hormones},
            baseline={h: float(hormones_raw[h]["baseline"]) for h in hormones},
            decay=float(meta["decay"]),
            intensities={k: float(v) for k, v in data["intensities"].items()},
            default_intensity=str(meta["default_intensity"]),
            neutral=str(meta["neutral"]),
            situations=situations,
            rules=rules,
            terminal=frozenset(meta.get("terminal", [])),
            directives={k: str(v) for k, v in data.get("directives", {}).items()},
            hint_prefix=str(meta["hint_prefix"]),
            max_hints=int(meta["max_hints"]),
            voice_section=str(texts["voice_section"]),
            backend_section=str(texts["backend_section"]),
            **{
                k: texts[k]
                for k in (
                    "tool_name",
                    "tool_description",
                    "arg_situation",
                    "arg_intensity",
                    "arg_reason",
                    "ack",
                    "pending_key",
                    "replace_heading",
                )
                if k in texts
            },
        )
        profile.validate()
        return profile

    # ---------------------------------------------------------------- prüfen

    def validate(self) -> None:
        """Wirft ``ProfileError`` mit allen Fehlern auf einmal."""
        errors: list[str] = []
        if not self.hormones:
            errors.append("keine Hormone")
        for h in self.baseline:
            if h not in self.hormones:
                errors.append(f"Grundwert für unbekanntes Hormon {h}")
        for h in self.hormones:
            if not 0.0 <= self.baseline.get(h, -1.0) <= 1.0:
                errors.append(f"Grundwert von {h} außerhalb 0..1")
        if not 0.0 <= self.decay <= 1.0:
            errors.append("decay außerhalb 0..1")
        if self.default_intensity not in self.intensities:
            errors.append(f"default_intensity {self.default_intensity!r} fehlt in [intensities]")
        if self.neutral not in self.situations:
            errors.append(f"neutral {self.neutral!r} fehlt in [situations]")
        known_profiles = {r.profile for r in self.rules}
        for s in self.situations.values():
            for h in (*s.deltas, *s.set_levels):
                if h not in self.hormones:
                    errors.append(f"Lage {s.name}: unbekanntes Hormon {h}")
            if s.force_profile:
                known_profiles.add(s.force_profile)
            if s.overrides_terminal and not s.force_profile:
                errors.append(f"Lage {s.name}: overrides_terminal braucht force_profile")
        if not self.rules or self.rules[-1].when:
            errors.append("die letzte Regel braucht eine leere Bedingung (Rückfall-Profil)")
        for r in self.rules:
            for c in r.when:
                if c.hormone not in self.hormones:
                    errors.append(f"Regel {r.profile}: unbekanntes Hormon {c.hormone}")
                if c.op not in _OPS:
                    errors.append(f"Regel {r.profile}: unbekannter Vergleich {c.op}")
        for p in known_profiles | self.terminal:
            if p not in self.directives:
                errors.append(f"Profil {p}: Hinweis fehlt in [directives]")
        for p in self.terminal:
            if p not in known_profiles:
                errors.append(f"endgültiges Profil {p} wird nie erreicht")
        if self.max_hints < 1:
            errors.append("max_hints muss mindestens 1 sein")
        if "{situations}" not in self.backend_section:
            errors.append("texts.backend_section braucht den Platzhalter {situations}")
        if errors:
            raise ProfileError(f"Profil {self.name}: " + "; ".join(errors))

    # ---------------------------------------------------------------- Hilfen

    @property
    def start_profile(self) -> str:
        return self.rules[-1].profile

    def tuned(self, baseline: Mapping[str, float] | None = None) -> HormoneProfile:
        """Kopie mit anderen Grundwerten („Charakter“ des Agenten), z. B. wärmer:
        ``profile.tuned(baseline={"oxytocin": 0.55})``. Nicht genannte Werte bleiben."""
        from dataclasses import replace

        new = replace(self, baseline={**self.baseline, **(baseline or {})})
        new.validate()
        return new

    def profile_for(self, levels: Mapping[str, float]) -> str:
        for rule in self.rules:
            if rule.check(levels):
                return rule.profile
        return self.start_profile  # pragma: no cover - die letzte Regel passt immer

    def hint(self, profile: str) -> str:
        return self.hint_prefix + self.directives[profile]
