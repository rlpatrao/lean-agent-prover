# Lean Agent Prover

A Claude Code project template that proves theorems in Lean 4 with a small team of agents.
Claude Code is the orchestrator. Lean checks every step, so an accepted proof is machine-checked, not just plausible.

## The idea, at small scale

The setup follows the same pattern as large agent-driven formal proofs, kept deliberately simple:

- **Many agents in parallel:** three explorers try different strategies at once.
- **Referees:** two independent agents re-check every proof and hunt for counterexamples.
- **A lemma graph:** `blueprint.json` lists the lemmas, what each means in plain words, and which ones it builds on. Agents only work on lemmas whose dependencies are proved.
- **Statements apart from proofs:** humans write `Statements/`, agents write `Proofs/`, so agents cannot quietly weaken what is being proved.
- **A final check:** `scripts/verify.py` confirms each statement is unchanged, each proof has exactly its statement's type, and only Lean's three standard axioms are used (`propext`, `Classical.choice`, `Quot.sound`).

## What's inside

```
CLAUDE.md                    How agents work here, plus the simplicity rules for all code
blueprint.json               The lemma graph: name, description, depends_on
Statements/<name>.lean       What must be proved (written by you)
Proofs/<name>.lean           The proof (written by the agents)
.claude/agents/explorer.md   Suggests proof ideas for one strategy. Edits nothing.
.claude/agents/prover.md     Writes one proof and runs the check until Lean accepts it.
.claude/agents/referee.md    Re-checks finished proofs and looks for counterexamples.
.claude/commands/prove.md    /prove: runs the agents over the lemma graph.
scripts/next_lemmas.py       Lists lemmas that are ready (dependencies proved).
scripts/check.sh             Builds one proof file. Fails on errors or a leftover sorry.
scripts/verify.py            Final check of every lemma: statement, type and axioms.
```

## The worked example

Four lemmas, all proved by the agents and accepted by Lean 4.22.0:

| Lemma | Statement | Proof |
|---|---|---|
| two_plus_two | 2 + 2 = 4 | `rfl`: Lean computes both sides |
| add_zero_right | n + 0 = n | `rfl`: true by the definition of addition |
| expand_product | (a + b)(a + b) = a·a + 2ab + b·b | a `calc` chain: multiply out, swap b·a to a·b, regroup |
| square_of_sum | (a + b)² = a² + 2ab + b² | a `calc` chain that reuses expand_product |

square_of_sum depends on expand_product in `blueprint.json`, so the agents proved expand_product first.

## Run it on your Mac

1. Install elan, the Lean version manager, then open a new terminal:
   ```
   curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
   ```
2. Get the project and download Mathlib's prebuilt files (a few GB, one time):
   ```
   git clone https://github.com/rlpatrao/lean-agent-prover ~/workspace/lean-agent-prover
   cd ~/workspace/lean-agent-prover
   lake exe cache get
   ```
3. Check everything:
   ```
   lake build
   python3 scripts/verify.py
   ```
   `All 4 lemmas verified` means Lean accepted every proof.

## Prove a new theorem

1. Add an entry to `blueprint.json` with a name, a description and `depends_on`.
2. Write `Statements/<name>.lean`:
   ```lean
   /-- Multiplying by one changes nothing. -/
   def Statement.mul_one_right : Prop :=
     ∀ x : Nat, x * 1 = x
   ```
3. Write `Proofs/<name>.lean`, importing the statement and any dependencies:
   ```lean
   import Statements.mul_one_right

   theorem mul_one_right : Statement.mul_one_right := by
     sorry
   ```
   Add `import Mathlib` at the top of either file if you need Mathlib.
4. Commit the statement: `scripts/verify.py` fails if `Statements/` differs from the last commit.
5. In Claude Code, from the project folder, run `/prove` (every ready lemma) or `/prove mul_one_right`.

## Going further

For large projects, the Lean FRO's comparator tool (github.com/leanprover/comparator) does the statement check more strictly than `scripts/verify.py`.
