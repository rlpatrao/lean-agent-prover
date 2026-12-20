"""Estimate what /prove will cost before any agent runs. This is an estimate, not a quote.

Usage: python3 scripts/estimate_cost.py [lemma_name]
"""
import json
import re
import sys
from pathlib import Path

# Anthropic API list prices in USD per million tokens, from Anthropic's published
# price list dated 2026-11-03, checked 2026-12-20. Check them again before relying on them.
PRICES_PER_MILLION_TOKENS = {
    "claude-opus-5-5": {"input": 4.00, "output": 20.00},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00},
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50},
}
# The agents use the same model as your Claude Code session. Set this to match it.
MODEL = "claude-opus-5-5"

# Agent calls for one lemma in one round, as /prove runs them.
CALLS_PER_LEMMA_PER_ROUND = {"explorer": 3, "prover": 1, "referee": 2}
MAX_ROUNDS = 3

# Rough tokens for one agent call. Each call re-reads its instructions and files on every
# step, so input is much larger than output. Low: one clean pass. High: retries and long errors.
# Prompt caching usually lowers the real bill; it is left out so the estimate errs high.
TOKENS_PER_CALL = {
    "low": {"input": 50_000, "output": 1_000},
    "high": {"input": 200_000, "output": 5_000},
}


def unproved_lemmas(only_name):
    """Names of lemmas in blueprint.json whose proof file still has a sorry."""
    lemmas = json.loads(Path("blueprint.json").read_text())
    names = []
    for lemma in lemmas:
        name = lemma["name"]
        if only_name and name != only_name:
            continue
        proof_text = Path(f"Proofs/{name}.lean").read_text()
        if re.search(r"\bsorry\b", proof_text):
            names.append(name)
    return names


def cost_in_dollars(calls, tokens_per_call):
    """Price a number of agent calls at the chosen model's rates."""
    prices = PRICES_PER_MILLION_TOKENS[MODEL]
    input_cost = calls * tokens_per_call["input"] * prices["input"] / 1_000_000
    output_cost = calls * tokens_per_call["output"] * prices["output"] / 1_000_000
    return input_cost + output_cost


def main():
    only_name = sys.argv[1] if len(sys.argv) > 1 else None
    names = unproved_lemmas(only_name)
    calls_per_round = sum(CALLS_PER_LEMMA_PER_ROUND.values())

    # Low: every lemma passes in round one. High: every lemma uses all rounds.
    calls_low = len(names) * calls_per_round
    calls_high = len(names) * calls_per_round * MAX_ROUNDS
    tokens_low = calls_low * sum(TOKENS_PER_CALL["low"].values())
    tokens_high = calls_high * sum(TOKENS_PER_CALL["high"].values())
    cost_low = cost_in_dollars(calls_low, TOKENS_PER_CALL["low"])
    cost_high = cost_in_dollars(calls_high, TOKENS_PER_CALL["high"])
    one_lemma_low = cost_in_dollars(calls_per_round, TOKENS_PER_CALL["low"])
    one_lemma_high = cost_in_dollars(calls_per_round * MAX_ROUNDS, TOKENS_PER_CALL["high"])

    print(f"Cost estimate for /prove on {MODEL} (an estimate, not a quote)")
    print(f"  Lemmas to prove:  {len(names)}  {', '.join(names)}")
    print(f"  Agent calls:      {calls_low} to {calls_high}")
    print(f"  Tokens:           {tokens_low:,} to {tokens_high:,}")
    print(f"  Cost (USD):       ${cost_low:.2f} to ${cost_high:.2f}")
    print(f"  Per lemma (USD):  ${one_lemma_low:.2f} to ${one_lemma_high:.2f}")
    if not names:
        print("Nothing to prove: every lemma in blueprint.json is already proved.")


if __name__ == "__main__":
    main()
