#!/usr/bin/env bash
# Usage: scripts/check.sh Proofs/some_lemma.lean
# Passes only if Lean accepts the file and no proof is left as `sorry`.
set -u

file="${1:-}"
if [ -z "$file" ]; then
  echo "Usage: scripts/check.sh Proofs/some_lemma.lean"
  exit 2
fi
if [ ! -f "$file" ]; then
  echo "No such file: $file"
  exit 2
fi

# Lake builds by module name, so Proofs/some_lemma.lean becomes Proofs.some_lemma.
module="${file%.lean}"
module="${module//\//.}"

output="$(lake build "$module" 2>&1)"
build_status=$?
echo "$output"

if [ $build_status -ne 0 ]; then
  echo "FAIL: Lean rejected $file"
  exit 1
fi
# `sorry` is only a warning in Lean, so it must be caught here.
if echo "$output" | grep -q "declaration uses 'sorry'"; then
  echo "FAIL: $file still contains sorry"
  exit 1
fi

echo "PASS: Lean accepted every proof in $file"
