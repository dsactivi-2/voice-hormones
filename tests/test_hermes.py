"""Hermes-Adapter (voice_hormones.hermes) mit einer Attrappe von Hermes' ctx, ohne Netz."""

import json
import logging
import subprocess
import sys
import tomllib
from pathlib import Path

from voice_hormones import HormoneProfile
from voice_hormones.hermes import HermesHormones, register

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "integrations" / "hermes" / "voice-hormones-lage"


class FakeCtx:
    def __init__(self) -> None:
        self.tools: dict[str, dict] = {}
        self.hooks: dict[str, list] = {}

    def register_tool(self, *, name, toolset, schema, handler, **kwargs) -> None:
        self.tools[name] = {"toolset": toolset, "schema": schema, "handler": handler}

    def register_hook(self, name, callback) -> None:
        self.hooks.setdefault(name, []).append(callback)


def test_off_registers_nothing(monkeypatch) -> None:
    monkeypatch.delenv("VOICE_HORMONES_ENABLED", raising=False)
    ctx = FakeCtx()
    assert register(ctx, "recruiting_de") is None
    assert ctx.tools == {} and ctx.hooks == {}


def test_on_without_profile_stays_off(monkeypatch) -> None:
    monkeypatch.setenv("VOICE_HORMONES_ENABLED", "true")
    monkeypatch.delenv("VOICE_HORMONES_PROFILE", raising=False)
    ctx = FakeCtx()
    assert register(ctx) is None
    assert ctx.tools == {}


def test_env_registers_tool_and_hook(monkeypatch) -> None:
    monkeypatch.setenv("VOICE_HORMONES_ENABLED", "true")
    monkeypatch.setenv("VOICE_HORMONES_PROFILE", "recruiting_bs")
    ctx = FakeCtx()
    hormones = register(ctx)
    assert hormones is not None
    tool = ctx.tools["update_hormones"]
    assert tool["toolset"] == "voice_hormones"
    params = tool["schema"]["parameters"]
    assert set(params["properties"]["situation"]["enum"]) == set(hormones.profile.situations)
    assert params["required"] == ["situation"]
    assert ctx.hooks["pre_llm_call"] == [hormones.context]


def test_hint_in_tool_result_and_every_turn_after() -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    first = h.context(session_id="s1", conversation_id="c1")
    assert p.replace_heading not in first["context"]
    assert "update_hormones" in first["context"]

    result = json.loads(
        h.handle({"situation": "zeitdruck", "intensity": "hoch"}, conversation_id="c1")
    )
    assert result[p.pending_key] == p.hint("tempo")

    # nächster Turn: Hook kennt nur die session_id, findet das Gespräch über den Alias
    later = h.context(session_id="s1")["context"]
    assert f"{p.replace_heading}\n{p.hint('tempo')}" in later

    # keine Änderung: kein neuer Hinweis im Ergebnis
    again = json.loads(
        h.handle({"situation": "zeitdruck", "intensity": "hoch"}, conversation_id="c1")
    )
    assert p.pending_key not in again


def test_conversations_are_separate() -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    h.handle({"situation": "schlechte_nachricht"}, conversation_id="a")
    assert p.hint("anteilnahme") in h.context(conversation_id="a")["context"]
    assert p.replace_heading not in h.context(conversation_id="b")["context"]
    assert h.session_tags(conversation_id="a") == ["hormones:on", "hormone_profile:anteilnahme"]
    assert h.session_tags(conversation_id="b") == []


def test_bad_input_never_raises_and_falls_back() -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    assert json.loads(h.handle(None)) == dict(p.ack)  # ohne Gesprächs-ID
    out = json.loads(h.handle({"situation": "erfunden", "intensity": "x"}, conversation_id="c"))
    assert p.pending_key not in out  # unbekannte Lage = neutral
    assert h.context() is not None


def test_reason_is_never_logged(caplog) -> None:
    p = HormoneProfile.builtin("recruiting_de")
    h = HermesHormones(p)
    with caplog.at_level(logging.DEBUG, logger="voice_hormones"):
        h.handle({"situation": "gereizt", "reason": "GEHEIMER-GRUND-123"}, conversation_id="c")
    assert "GEHEIMER-GRUND-123" not in caplog.text
    assert all("GEHEIMER-GRUND-123" not in str(r.__dict__) for r in caplog.records)


def test_state_is_capped() -> None:
    h = HermesHormones(HormoneProfile.builtin("recruiting_de"), max_conversations=3)
    for i in range(5):
        h.handle({"situation": "interesse"}, conversation_id=f"c{i}")
    assert len(h._states) == 3


def test_hermes_module_works_without_livekit() -> None:
    code = (
        "import sys; sys.modules['livekit'] = None; sys.modules['livekit.agents'] = None;"
        "from voice_hormones.hermes import HermesHormones;"
        "from voice_hormones import HormoneProfile;"
        "HermesHormones(HormoneProfile.builtin('recruiting_bs'))"
    )
    subprocess.run([sys.executable, "-c", code], check=True)


def test_plugin_template() -> None:
    import yaml  # noqa: PLC0415

    meta = yaml.safe_load((PLUGIN / "plugin.yaml").read_text(encoding="utf-8"))
    version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"][
        "version"
    ]
    assert meta["name"] == "voice-hormones-lage"
    assert meta["version"] == version
    assert meta["provides_tools"] == ["update_hormones"]
    assert "def register(ctx)" in (PLUGIN / "__init__.py").read_text(encoding="utf-8")


def test_plugin_template_registers(monkeypatch) -> None:
    import importlib.util  # noqa: PLC0415

    monkeypatch.setenv("VOICE_HORMONES_ENABLED", "true")
    monkeypatch.setenv("VOICE_HORMONES_PROFILE", "support_de")
    spec = importlib.util.spec_from_file_location("voice_hormones_lage", PLUGIN / "__init__.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    ctx = FakeCtx()
    module.register(ctx)
    assert "update_hormones" in ctx.tools
    assert "pre_llm_call" in ctx.hooks


# ---------------------------------------------------------------- Issue #11


def _plugin_module():
    import importlib.util  # noqa: PLC0415

    spec = importlib.util.spec_from_file_location("voice_hormones_lage_t", PLUGIN / "__init__.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_vendored_copy_matches_src() -> None:
    """_vendor/ muss gleich src/ sein; sonst: bash scripts/hermes-vendor.sh"""
    src = ROOT / "src" / "voice_hormones"
    vendor = PLUGIN / "_vendor" / "voice_hormones"

    def files(base: Path) -> dict[str, bytes]:
        return {
            str(p.relative_to(base)): p.read_bytes()
            for p in sorted(base.rglob("*"))
            if p.is_file() and p.suffix in {".py", ".toml"}
        }

    assert files(vendor) == files(src), "bash scripts/hermes-vendor.sh ausführen"


def test_settings_profile_env_wins_over_process(tmp_path) -> None:
    m = _plugin_module()
    plugin_dir = tmp_path / "profiles" / "marge" / "plugins" / "voice-hormones-lage"
    plugin_dir.mkdir(parents=True)
    (tmp_path / "profiles" / "marge" / ".env").write_text(
        "# Kommentar\n"
        "OTHER_SECRET=nicht-lesen\n"
        "export VOICE_HORMONES_ENABLED=true\n"
        'VOICE_HORMONES_PROFILE="support_de"\n'
        "VOICE_HORMONES_SRC=/x/src  # Notiz\n",
        encoding="utf-8",
    )
    values, source = m.settings(
        plugin_dir, {"VOICE_HORMONES_PROFILE": "recruiting_bs", "VOICE_HORMONES_ENABLED": "false"}
    )
    assert values == {
        "VOICE_HORMONES_ENABLED": "true",
        "VOICE_HORMONES_PROFILE": "support_de",
        "VOICE_HORMONES_SRC": "/x/src",
    }
    assert source.endswith(".env")


def test_settings_without_values_is_off(tmp_path) -> None:
    m = _plugin_module()
    plugin_dir = tmp_path / "profiles" / "x" / "plugins" / "voice-hormones-lage"
    plugin_dir.mkdir(parents=True)
    values, source = m.settings(plugin_dir, {})
    assert values == {} and source == "keine"


def test_installed_copy_loads_without_repo_and_livekit(tmp_path) -> None:
    """Wie nach „hermes plugins install“: Kopie unter profiles/<p>/plugins/, .env daneben."""
    import shutil  # noqa: PLC0415

    profile = tmp_path / "profiles" / "marge"
    dst = profile / "plugins" / "voice-hormones-lage"
    shutil.copytree(PLUGIN, dst, ignore=shutil.ignore_patterns("__pycache__"))
    (profile / ".env").write_text(
        "VOICE_HORMONES_ENABLED=true\nVOICE_HORMONES_PROFILE=recruiting_bs\n", encoding="utf-8"
    )
    code = f"""
import importlib.util, sys
sys.modules['livekit'] = None; sys.modules['livekit.agents'] = None
sys.path = [p for p in sys.path if 'voice-hormones' not in p and 'site-packages' not in p]
assert 'voice_hormones' not in sys.modules
class Ctx:
    tools = {{}}; hooks = {{}}
    def register_tool(self, *, name, toolset, schema, handler, **kw): self.tools[name] = schema
    def register_hook(self, name, cb): self.hooks[name] = cb
spec = importlib.util.spec_from_file_location('lage', {str(dst / "__init__.py")!r})
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ctx = Ctx(); m.register(ctx)
import voice_hormones
assert '_vendor' in voice_hormones.__file__, voice_hormones.__file__
assert 'update_hormones' in ctx.tools and 'pre_llm_call' in ctx.hooks
print('ok')
"""
    env = {"PATH": "/usr/bin:/bin"}
    out = subprocess.run(
        [sys.executable, "-I", "-c", code], check=True, capture_output=True, text=True, env=env
    )
    assert out.stdout.strip() == "ok"


def test_installed_copy_stays_off_without_settings(tmp_path) -> None:
    import shutil  # noqa: PLC0415

    profile = tmp_path / "profiles" / "nova"
    dst = profile / "plugins" / "voice-hormones-lage"
    shutil.copytree(PLUGIN, dst, ignore=shutil.ignore_patterns("__pycache__"))
    code = f"""
import importlib.util, sys
sys.modules['livekit'] = None
class Ctx:
    tools = {{}}
    def register_tool(self, **kw): self.tools[kw['name']] = 1
    def register_hook(self, *a): self.tools['hook'] = 1
spec = importlib.util.spec_from_file_location('lage', {str(dst / "__init__.py")!r})
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ctx = Ctx(); m.register(ctx)
assert ctx.tools == {{}}, ctx.tools
print('ok')
"""
    out = subprocess.run(
        [sys.executable, "-I", "-c", code],
        check=True,
        capture_output=True,
        text=True,
        env={"PATH": "/usr/bin:/bin"},
    )
    assert out.stdout.strip() == "ok"
