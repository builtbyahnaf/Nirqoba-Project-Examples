#!/usr/bin/env bash
# Check, then build the native Win32 game from its project manifest.
set -uo pipefail
cd "$(dirname "$0")"

nirqoba check || exit 1

if nirqoba build -O2 -o hillclimb.exe; then
  echo "== built hillclimb.exe =="
else
  echo "== build failed =="
  exit 1
fi
