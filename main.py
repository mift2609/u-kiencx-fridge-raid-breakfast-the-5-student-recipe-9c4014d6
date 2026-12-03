"""Fridge-Raid Protein Scramble -- make.fun bounty entry.

Validates the entry text (non-empty, has numbered steps and ingredient
quantities) and writes it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only, no network, no randomness.
"""

import os
import re
import sys

ENTRY = (
    "Fridge-Raid Protein Scramble (10 min): 2 eggs, 100 g tofu or leftover "
    "chicken, 1 slice cheese, 1 tomato, 1 slice bread. 1) Dice tomato and "
    "tofu. 2) Fry tofu 2 min in a little oil. 3) Add beaten eggs + torn "
    "cheese, scramble 3 min. 4) Serve on toast with tomato. About 25 g "
    "protein, one pan, no fancy gear."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry text is empty")
    steps = re.findall(r"\b[1-9]\)", text)
    if len(steps) < 2:
        raise ValueError("entry text must contain numbered steps")
    quantities = re.findall(r"\b\d+\s*(?:g|eggs|slice|tomato)\b", text)
    if len(quantities) < 2:
        raise ValueError("entry text must contain ingredient quantities")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
