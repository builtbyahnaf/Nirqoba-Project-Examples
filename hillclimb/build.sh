#!/usr/bin/env bash
# Check, then build, with the two workarounds this toolchain needs.
set -uo pipefail
cd "$(dirname "$0")"

SDK_LIB="/c/Program Files/Nirqoba/lib/nrqoba_runtime.lib"
STAGED="build/msvc-release/lib/nirqoba_runtime.lib"
mkdir -p build/msvc-release/lib
if [ -f "$SDK_LIB" ] && [ ! -f "$STAGED" ]; then
  cp "$SDK_LIB" "$STAGED"
fi

nirqoba check src/main.nrqba || exit 1

if nirqoba build src/main.nrqba -o hillclimb.exe 2>build/link.log; then
  echo "== built hillclimb.exe =="
else
  echo "== runtime is behind the compiler, linking tools/runtime_shim.c =="
  gcc -c -O2 -o tools/runtime_shim.obj tools/runtime_shim.c || exit 1
  nirqoba build src/main.nrqba -o hillclimb.exe --link-arg tools/runtime_shim.obj || exit 1
  echo "== built hillclimb.exe (shimmed runtime) =="
fi
rm -f main.obj
