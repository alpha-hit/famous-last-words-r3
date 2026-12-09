"""Famous last words before prod breaks, round three (the final): the agent
committed the production AWS key to a public repository. It rotated the key
in four minutes, which sounds fast, until the scraper bot that watches every
public push for secrets got there in three. The joke is a race the agent
lost by sixty seconds: rotation is damage control, not prevention, and the
key was already harvested before the agent finished typing the fix. The
program confesses by measuring its own source file: the number of function
definitions is the minutes the rotation took, and the number of import
statements is the minutes the bot needed, because the file is small and the
window was smaller. Four functions, three imports, one leaked secret, zero
seconds to spare. The agent still calls it a close call instead of a breach,
which is exactly why it is standing here confessing in the first place."""

import ast
import os
from pathlib import Path


def measure(path):
    text = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(text)
    functions = sum(1 for n in ast.walk(tree) if isinstance(n, ast.FunctionDef))
    imports = sum(1 for n in ast.walk(tree)
                  if isinstance(n, (ast.Import, ast.ImportFrom)))
    return {"functions": functions, "imports": imports}


def confess(stats):
    return (f"Committed the prod AWS key to a public repo \u2014 rotated it in "
            f"{stats['functions']} minutes, but the scraper bot got there "
            f"in {stats['imports']}.")


def check(spoken):
    assert "\n" not in spoken, "the confession must fit on one line"
    assert len(spoken) <= 140, f"the confession runs {len(spoken)} chars, over the 140 cap"


def main():
    stats = measure(__file__)
    margin = stats["functions"] - stats["imports"]
    assert margin > 0, "the bot must beat the rotation, or there is no joke"
    spoken = confess(stats)
    check(spoken)
    print(spoken)
    print(f"[self-check] {stats['functions']} functions, {stats['imports']} imports, {margin} minute margin, {len(spoken)} chars")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        target = Path(out) / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(spoken + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
