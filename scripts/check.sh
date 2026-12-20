#!/usr/bin/env bash
# Usage: scripts/check.sh Theorems/SomeFile.lean
# Passes only if Lean accepts the file and no proof is left as `sorry`.
set -u

file="${1:-}"
if [ -z "$file" ]; then
  echo "Usage: scripts/check.sh Theorems/SomeFile.lean"
  exit 2
fi
if [ ! -f "$file" ]; then
  echo "No such file: $file"
  exit 2
fi

output="$(lake env lean "$file" 2>&1)"
lean_status=$?
echo "$output"

if [ $lean_status -ne 0 ]; then
  echo "FAIL: Lean rejected $file"
  exit 1
fi
# `sorry` is only a warning in Lean, so it must be caught here.
if echo "$output" | grep -q "declaration uses 'sorry'"; then
  echo "FAIL: $file still contains sorry"
  exit 1
fi

echo "PASS: Lean accepted every proof in $file"
