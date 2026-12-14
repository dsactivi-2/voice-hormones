#!/usr/bin/env bash
# Kopiert das Paket src/voice_hormones in das Hermes-Plugin, damit es nach
# „hermes plugins install“ ohne Klon und ohne Paket-Installation lädt (Issue #11).
# Aufruf aus dem Repo-Wurzelordner: bash scripts/hermes-vendor.sh
# Test tests/test_hermes.py::test_vendored_copy_matches_src prüft, dass beide gleich sind.
set -euo pipefail
cd "$(dirname "$0")/.."
DST=integrations/hermes/voice-hormones-lage/_vendor/voice_hormones
rm -rf "$DST"
mkdir -p "$DST/profiles"
cp src/voice_hormones/*.py "$DST/"
cp src/voice_hormones/profiles/*.toml src/voice_hormones/profiles/__init__.py "$DST/profiles/"
echo "$DST aktualisiert"
