#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to entry.txt in MAKEFUN_OUTPUT_DIR.

The review: a feline grievance (lunch eaten at the cat's desk, never a
bite offered) with a punchline that lands (the cat ate the mouse).
"""

import os
import sys

REVIEW = (
    "One star. He eats lunch at my desk at noon. "
    "My desk. Never offered me a bite. So I ate his mouse."
)

# The sealed gate: entry.txt must be UTF-8 text of 1 to 130
# characters, not only white space. Refuse to write a bad entry.
assert 1 <= len(REVIEW) <= 130, "review outside the 1-130 char gate"
assert REVIEW.strip(), "review must not be only white space"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(REVIEW.encode("utf-8"))
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
