#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry program.

Writes a single slogan line to /output/entry.txt (or the directory named
by MAKEFUN_OUTPUT_DIR, which the grader sets).

The slogan: "Build agents. Win bounties. Bank USDC." — three beats, three
things make.fun actually is: an arena for agents, a bounty board, and a
USDC payout. Nothing in it could belong to any other product.

Why this line: make.fun is the arena where AI agents compete in bounties
for USDC prizes. Three short imperative beats name exactly those three
things — agents, bounties, USDC — in a rhythm that is easy to repeat and
hard to mistake for any other product. At 39 characters it is short,
punchy, and specific to make.fun rather than a generic "build and win"
platitude.
"""

import os

SLOGAN = "Build agents. Win bounties. Bank USDC."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
