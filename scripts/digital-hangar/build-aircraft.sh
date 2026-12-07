#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
slug="${1:?Supply an aircraft slug from scripts/digital-hangar/aircraft}"
work="${AERONAUT_HANGAR_WORK:-/tmp/aeronaut-digital-hangar}"
mkdir -p "$work/$slug"
blender --background --threads "${AERONAUT_BLENDER_THREADS:-2}" --python-exit-code 1 \
  --python scripts/digital-hangar/build.py -- "$slug" --work "$work" --skip-renders \
  >"$work/$slug/build.log" 2>&1
node scripts/digital-hangar/pack.mjs "$work" "$slug" --geometry-only
blender --background --threads "${AERONAUT_BLENDER_THREADS:-2}" --python-exit-code 1 \
  --python scripts/digital-hangar/build.py -- "$slug" --work "$work" --only-renders \
  >"$work/$slug/render.log" 2>&1
node scripts/digital-hangar/pack.mjs "$work" "$slug"
