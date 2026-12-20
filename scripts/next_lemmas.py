"""Print the lemmas that are ready to prove: not proved yet, and every dependency proved."""
import json
import re
from pathlib import Path


def load_blueprint():
    """Return the list of lemmas in blueprint.json."""
    return json.loads(Path("blueprint.json").read_text())


def is_proved(name):
    """A lemma counts as proved here once its proof file has no `sorry` left."""
    proof_text = Path(f"Proofs/{name}.lean").read_text()
    return re.search(r"\bsorry\b", proof_text) is None


def main():
    lemmas = load_blueprint()
    proved = {lemma["name"] for lemma in lemmas if is_proved(lemma["name"])}

    ready = []
    for lemma in lemmas:
        if lemma["name"] in proved:
            continue
        if all(dependency in proved for dependency in lemma["depends_on"]):
            ready.append(lemma["name"])

    print(f"Proved: {len(proved)} of {len(lemmas)}")
    for name in ready:
        print(f"Ready: {name}")
    if not ready and len(proved) < len(lemmas):
        print("Nothing ready: check depends_on in blueprint.json")


if __name__ == "__main__":
    main()
