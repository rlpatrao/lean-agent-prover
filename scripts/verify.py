"""Final check of every lemma in blueprint.json.

For each lemma it confirms that the statement file is unchanged since the last commit,
that the proof has exactly the type written in the statement file,
and that the proof uses only Lean's three standard axioms (no sorry).
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def run(command):
    """Run a command and return (exit code, combined output)."""
    result = subprocess.run(command, capture_output=True, text=True)
    return result.returncode, result.stdout + result.stderr


def statements_unchanged():
    """Statements must match the last commit, so agents cannot weaken what is proved."""
    _, changes = run(["git", "status", "--porcelain", "--", "Statements"])
    if changes.strip():
        print("FAIL: Statements/ differs from the last commit. Commit new statements before proving:")
        print(changes)
        return False
    return True


def axioms_used(lean_output, name):
    """Read the axiom list from Lean's `#print axioms` output."""
    if f"'{name}' does not depend on any axioms" in lean_output:
        return set()
    match = re.search(rf"'{re.escape(name)}' depends on axioms: \[(.*?)\]", lean_output, re.DOTALL)
    if match is None:
        return None
    return {axiom.strip() for axiom in match.group(1).split(",")}


def check_lemma(name):
    """Return an error message for this lemma, or None if it passes."""
    # `example : Statement.x := x` only compiles if the proof's type is exactly the statement.
    check_file = f"import Proofs.{name}\nexample : Statement.{name} := {name}\n#print axioms {name}\n"
    with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as handle:
        handle.write(check_file)
    code, output = run(["lake", "env", "lean", handle.name])
    Path(handle.name).unlink()

    if code != 0:
        return "proof does not match its statement:\n" + output
    axioms = axioms_used(output, name)
    if axioms is None:
        return "could not read the axioms Lean reported:\n" + output
    extra = axioms - STANDARD_AXIOMS
    if extra:
        return "uses non-standard axioms (sorryAx means a sorry is left): " + ", ".join(sorted(extra))
    return None


def main():
    if not statements_unchanged():
        sys.exit(1)

    code, output = run(["lake", "build"])
    if code != 0:
        print(output)
        print("FAIL: lake build failed")
        sys.exit(1)

    lemmas = json.loads(Path("blueprint.json").read_text())
    failures = 0
    for lemma in lemmas:
        error = check_lemma(lemma["name"])
        if error:
            failures += 1
            print(f"FAIL {lemma['name']}: {error}")
        else:
            print(f"PASS {lemma['name']}")

    if failures:
        sys.exit(1)
    print(f"All {len(lemmas)} lemmas verified: statements unchanged, standard axioms only.")


if __name__ == "__main__":
    main()
