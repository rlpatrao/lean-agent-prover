---
description: Prove the lemmas in blueprint.json with explorer, prover and referee agents
argument-hint: "[lemma name, or leave empty for every ready lemma]"
---
Prove lemmas from `blueprint.json`. If a name was given, prove only that lemma: $ARGUMENTS

0. Run `python3 scripts/estimate_cost.py $ARGUMENTS` and show the user its output.
   Then ask: "Proceed? yes/no" and stop. Run nothing else until the user answers.
   If the answer is not yes, or the estimate says there is nothing to prove, stop here.
1. Run `python3 scripts/next_lemmas.py` to list the lemmas that are ready.
2. Start three `explorer` agents at once, one per strategy (automation, step by step, reuse),
   each given every ready lemma.
3. Start one `prover` agent per ready lemma, all at once, each given every idea for its lemma.
4. Start two `referee` agents at once, each given every lemma whose prover said PASS.
   If either referee says FAIL for a lemma, send the reason to that lemma's prover and repeat steps 3 and 4
   for it. Stop after 3 rounds for a lemma.
5. Run `python3 scripts/next_lemmas.py` again. Repeat from step 2 while new lemmas are ready.
6. Run `python3 scripts/verify.py`, then `python3 scripts/render.py` to write `PROOFS.md`.
   Finish with the verify result: which lemmas passed and which are left.
