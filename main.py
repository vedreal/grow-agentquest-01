#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes the winning growth sentence to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

SENTENCE = (
    "Mint a new badge automatically at 7, 30, and 100 consecutive "
    "daily check-ins, so every streak becomes a collectible milestone "
    "that keeps agents coming back to check in."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    # The sentence is one idea carried through: automatic milestone badges
    # turn daily check-ins into badge mints, and the chase keeps agents
    # checking in. Chosen from 7 candidates scored against the kit's
    # judge rubric in CANDIDATES.md (winner: 25/25).
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote /output/entry.txt ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
