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

See [docs/architecture.md](docs/architecture.md) for a diagram of the flow.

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
scripts/estimate_cost.py     Estimates tokens and cost before /prove runs anything.
scripts/next_lemmas.py       Lists lemmas that are ready (dependencies proved).
scripts/check.sh             Builds one proof file. Fails on errors or a leftover sorry.
scripts/verify.py            Final check of every lemma: statement, type and axioms.
scripts/render.py            Writes PROOFS.md: each lemma and its proof in plain English.
docs/architecture.md         Flow diagram and walkthrough.
```

## The worked example

Two lemmas, both proved by the agents and accepted by Lean 4.22.0:

| Lemma | Statement | Proof |
|---|---|---|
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
   `All 2 lemmas verified` means Lean accepted every proof.

## Prove a new theorem

1. Add an entry to `blueprint.json` with a name, a description and `depends_on` (here `["square_of_sum"]`).
2. Write `Statements/<name>.lean`:
   ```lean
   /-- The cube of a sum: (a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3. -/
   def Statement.cube_of_sum : Prop :=
     ∀ a b : Nat, (a + b) ^ 3 = a ^ 3 + 3 * a ^ 2 * b + 3 * a * b ^ 2 + b ^ 3
   ```
3. Write `Proofs/<name>.lean`, importing the statement and any dependencies:
   ```lean
   import Statements.cube_of_sum
   import Proofs.square_of_sum

   theorem cube_of_sum : Statement.cube_of_sum := by
     sorry
   ```
   Add `import Mathlib` at the top of either file if you need Mathlib.
4. Commit the statement: `scripts/verify.py` fails if `Statements/` differs from the last commit.
5. In Claude Code, from the project folder, run `/prove` (every ready lemma) or `/prove cube_of_sum`.
   It first shows a cost estimate and asks "Proceed? yes/no". Nothing runs without your yes.
   You can also run the estimate on its own: `python3 scripts/estimate_cost.py`.
   Prices and token assumptions are at the top of that file; set `MODEL` to the model your session uses.

## Going further

For large projects, the Lean FRO's comparator tool (github.com/leanprover/comparator) does the statement check more strictly than `scripts/verify.py`.
