#!/usr/bin/env bash
# Baut je Skill eine .skill-Datei (ZIP mit dem Skill-Ordner) zum Hochladen in claude.ai.
# Aufruf aus dem Repo-Wurzelordner: bash scripts/skill-pakete.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
for dir in skills/*/; do
  name="$(basename "$dir")"
  rm -f "dist/$name.skill"
  (cd skills && zip -qr "../dist/$name.skill" "$name")
  echo "dist/$name.skill"
done
