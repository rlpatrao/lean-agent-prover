# How it works

```mermaid
flowchart TD
    you["You write<br/>Statements/&lt;name&gt;.lean<br/>+ an entry in blueprint.json<br/>+ Proofs/&lt;name&gt;.lean with sorry<br/>then commit"]
    prove["/prove<br/>Claude Code orchestrator"]
    estimate["scripts/estimate_cost.py<br/>lemmas, agent calls,<br/>tokens, cost low to high"]
    approve{"You approve?<br/>Proceed? yes/no"}
    stop["Stop: nothing runs"]
    next["scripts/next_lemmas.py<br/>lists lemmas whose<br/>dependencies are proved"]

    subgraph explore["Explore (3 agents at once)"]
        e1["explorer<br/>automation"]
        e2["explorer<br/>step by step"]
        e3["explorer<br/>reuse"]
    end

    prover["prover<br/>one per ready lemma<br/>writes Proofs/&lt;name&gt;.lean"]
    lean{"scripts/check.sh<br/>lake build<br/>Lean accepts, no sorry?"}

    subgraph referee["Referee (2 agents at once)"]
        r1["referee A<br/>runs verify.py, hunts<br/>for counterexamples"]
        r2["referee B<br/>same checks,<br/>independently"]
    end

    agree{"Both referees<br/>PASS?"}
    more{"More lemmas<br/>ready?"}
    verify["scripts/verify.py<br/>statement unchanged since commit<br/>proof has exactly the statement's type<br/>only standard axioms"]
    done["Report what passed<br/>and what is left"]

    you --> prove --> estimate --> approve
    approve -- no --> stop
    approve -- yes --> next --> explore
    e1 --> prover
    e2 --> prover
    e3 --> prover
    prover --> lean
    lean -- "error: fix and retry (up to 5 tries)" --> prover
    lean -- PASS --> referee
    r1 --> agree
    r2 --> agree
    agree -- "FAIL: reason goes back (up to 3 rounds)" --> prover
    agree -- PASS --> more
    more -- yes --> next
    more -- no --> verify --> done
```

## Walkthrough

1. **You state the goal.** You write what must be proved in `Statements/`, add it to `blueprint.json` with a plain description and the lemmas it builds on, add a proof file that says `sorry`, and commit. Agents never edit `Statements/`.
2. **Claude Code orchestrates.** `/prove` (in `.claude/commands/prove.md`) is the plan Claude Code follows. It starts every agent and passes results between them.
3. **Estimate and approve.** Before any agent starts, `estimate_cost.py` counts the unproved lemmas and prints the agent calls, tokens and a low-to-high cost in USD. Claude Code shows it and asks "Proceed? yes/no". Without a yes, nothing runs.
4. **Pick the work.** `next_lemmas.py` lists the lemmas that are not proved yet and whose dependencies are all proved. In the example, `square_of_sum` waits until `expand_product` is done.
5. **Explore.** Three explorers run at the same time, each with one strategy: automation (`grind`, `simp`, `omega`), step by step (`calc` with library lemmas), and reuse (lemmas already proved). They only suggest; they edit nothing.
6. **Prove.** One prover per ready lemma takes all the ideas, writes the proof and runs `check.sh`. Lean is the judge: on an error the prover reads it, fixes the proof and tries again, up to 5 times.
7. **Referee.** Two referees work independently. Each runs `verify.py`, checks that the statement really says what the description says, and tries small values to hunt for a counterexample. If either says FAIL, the reason goes back to the prover, up to 3 rounds.
8. **Repeat.** Proving a lemma can unlock others in the graph, so Claude Code goes back to step 4 until nothing more is ready.
9. **Verify.** At the end, `verify.py` is the final word for every lemma: the statement matches the last commit, the proof has exactly the statement's type, and it uses only Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). A leftover `sorry` shows up as an extra axiom and fails. Claude Code then reports what passed and what is left.
