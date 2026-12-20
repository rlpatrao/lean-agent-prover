# Lean Agent Prover

A Claude Code project template that proves theorems in Lean 4 using three small agents.
Lean checks every step of the proof, so a passing proof is machine-checked rather than just plausible.

## What Lean is

Lean is a programming language and proof checker. You write a theorem as a statement and a proof as code.
Lean only accepts the file if every step follows from the rules of logic and the library.
That is the formal, machine-checked approach that research teams use for verified mathematics:
an AI may suggest the proof, but Lean is the final judge.

## What's inside

```
CLAUDE.md                 How agents work here, plus the simplicity rules for all code
.claude/agents/explorer.md   Suggests proof ideas. Edits nothing.
.claude/agents/prover.md     Writes the proof and runs the checker until Lean accepts it.
.claude/agents/checker.md    Confirms Lean accepts it and the statement was not changed.
.claude/commands/prove.md    The /prove command that runs the three agents in order.
scripts/check.sh          Runs Lean on one file. Fails on errors or a leftover `sorry`.
Theorems/                 One theorem file each. Every file here is built.
templates/NewTheorem.lean Starting point for a new theorem.
```

The project uses core Lean 4 (no Mathlib), so it builds in seconds with nothing extra to download.

## The worked examples

`Theorems/Warmup.lean`
- `2 + 2 = 4` and `n + 0 = n`, both proved by `rfl`: Lean computes both sides and sees they are the same.

`Theorems/SquareOfSum.lean`: (a + b)² = a² + 2ab + b² for natural numbers, proved two ways.
- `square_of_sum`: one line, `grind`. Lean's built-in algebra solver expands and compares both sides.
- `square_of_sum_by_steps`: a `calc` chain, one small step per line:
  1. (a + b)² is (a + b)(a + b).
  2. Multiply out: a·a + a·b + (b·a + b·b).
  3. Swap b·a to a·b.
  4. Rewrite 2·a·b as a·b + a·b and regroup.
  5. Turn a·a and b·b back into a² and b².

These were proved by running the agents: the explorer suggested `rfl`, `grind` and the `calc` steps,
the prover wrote them, and Lean 4.22.0 accepted them on the first try.

## Run it on your Mac

1. Install elan, the Lean version manager:
   ```
   curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
   ```
   Then open a new terminal.
2. Build the project (the first build downloads Lean 4.22.0):
   ```
   cd ~/workspace/lean-agent-prover
   lake build
   ```
   `Build completed successfully` means Lean accepted every proof.
3. Check one file:
   ```
   scripts/check.sh Theorems/SquareOfSum.lean
   ```

## Prove a new theorem

1. Copy the template and give it a name:
   ```
   cp templates/NewTheorem.lean Theorems/MulOne.lean
   ```
2. Edit the statement. Leave `sorry` as the proof.
3. In Claude Code, from the project folder, run:
   ```
   /prove Theorems/MulOne.lean
   ```
4. The explorer suggests ideas, the prover writes the proof and runs Lean, and the checker
   confirms the result. It stops after 3 rounds if Lean still rejects the proof.

For harder theorems, statements about real numbers, or anything needing a large library of results,
add Mathlib to `lakefile.toml`. That download is large, which is why this template leaves it out.
