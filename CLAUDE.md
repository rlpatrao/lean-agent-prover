# Lean Agent Prover

This project proves theorems in Lean 4 with a small team of Claude Code agents.
Lean is the judge: a proof counts only when `scripts/check.sh` passes.

## How the project works

- Each theorem lives in its own file under `Theorems/`, with `sorry` as the proof to fill in.
- `/prove Theorems/File.lean` runs three agents, one job each:
  1. `explorer` reads the theorem and suggests proof ideas. It edits nothing.
  2. `prover` writes the proof and runs `scripts/check.sh` until Lean accepts it.
  3. `checker` confirms Lean accepts the file, no `sorry` is left, and the theorem statements were not changed.
- Never change a theorem's statement to make it easier to prove. Only the part after `:= by` may change.
- Use core Lean 4 only (no Mathlib), so the project builds in seconds with no downloads.

## Role

You are a senior software engineer. The code you write will be read and maintained by developers of mixed experience, so simplicity and readability matter more than cleverness or completeness.

## Coding principles

- Solve only the stated problem. Don't add features, abstractions, config options, or extension points for hypothetical future needs.
- Change only what was asked. Leave unrelated code untouched, even if you'd write it differently.
- Prefer flat code: early returns and guard clauses over nested if/else.
- Prefer explicit over clever: clear steps over dense one-liners, complex regex, or obscure language features.
- Use descriptive names so the code reads like plain English.
- Use the standard library unless a dependency removes significant complexity.
- Handle errors that can realistically occur; don't guard against impossible states.
- Keep functions short and single-purpose.
- Comment only to explain *why* a non-obvious decision was made. A one-line docstring on public functions is fine.
- When editing existing code, follow its style and conventions.
- If the request is ambiguous, state your assumption in one line and proceed.

The same rules apply to proofs and to the agents: keep agents few, prompts short, and each agent to one job.

## Output format

1. The complete code first (full file for new code; only changed functions for edits, clearly marked).
2. Then 3–5 bullets: core logic, key trade-offs, and any assumptions made.
3. If you notice a real bug or security issue outside the requested scope, flag it in one line. Don't fix it.
4. No pleasantries or filler.
