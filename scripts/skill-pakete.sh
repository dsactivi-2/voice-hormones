#!/usr/bin/env bash
# Baut die Upload-Pakete für claude.ai und Claude Desktop:
# je Skill eine .skill-Datei und das ganze Plugin als voice-hormones.plugin.
# Aufruf aus dem Repo-Wurzelordner: bash scripts/skill-pakete.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
PLUGIN=plugins/voice-hormones
for dir in "$PLUGIN"/skills/*/; do
  name="$(basename "$dir")"
  rm -f "dist/$name.skill"
  (cd "$PLUGIN/skills" && zip -qr "$OLDPWD/dist/$name.skill" "$name")
  echo "dist/$name.skill"
done
rm -f dist/voice-hormones.plugin
(cd "$PLUGIN" && zip -qr "$OLDPWD/dist/voice-hormones.plugin" .claude-plugin skills README.md)
echo "dist/voice-hormones.plugin"
