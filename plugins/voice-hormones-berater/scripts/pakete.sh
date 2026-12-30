#!/usr/bin/env bash
# Baut die Upload-Pakete für claude.ai und Claude Desktop:
# das ganze Plugin als dist/voice-hormones-berater.plugin und je Skill eine .skill-Datei.
# Aufruf aus dem Repo-Wurzelordner: bash scripts/pakete.sh
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tests/check.py
mkdir -p dist
for dir in skills/*/; do
  name="$(basename "$dir")"
  rm -f "dist/$name.skill"
  (cd skills && zip -qr "../dist/$name.skill" "$name")
  echo "dist/$name.skill"
done
rm -f dist/voice-hormones-berater.plugin
zip -qr dist/voice-hormones-berater.plugin .claude-plugin plugin.json plugin.yaml __init__.py agents skills README.md CHANGELOG.md
echo "dist/voice-hormones-berater.plugin"
