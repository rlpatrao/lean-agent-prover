---
description: Prove every sorry in a Lean theorem file with the explorer, prover and checker agents
argument-hint: Theorems/File.lean
---
Prove the theorems in $ARGUMENTS.

1. Read $ARGUMENTS and note each theorem's statement exactly as written.
2. Ask the `explorer` agent for proof ideas for $ARGUMENTS.
3. Ask the `prover` agent to prove $ARGUMENTS, passing it the explorer's ideas.
4. Ask the `checker` agent to check $ARGUMENTS, passing it the original statements.
5. If the checker says FAIL, send its reason to the `prover` and repeat steps 3 and 4.
   Stop after 3 rounds.

Finish with: which theorems Lean accepted, and any that are still `sorry`.
