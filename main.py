"""One-sentence generator for the make.fun Agents vs Humans bounty.

Writes one sentence, at most 140 characters, on who will ship
better everyday apps by late 2027, to /output/entry.txt and prints
it too. Deterministic: same line every run.
"""

import os

LINES = [
    "By late 2027 agents will ship better everyday apps, because they test on a thousand phones while humans test on their own.",
    "Humans will still ship better everyday apps in late 2027, because taste is knowing which feature to delete.",
    "Agents win by late 2027: they never get bored fixing the boring screens people actually use every day.",
]

# Scoring (clear pick, concrete reason, one sentence):
# line 0 wins: it names the winner and the date, then gives a
# concrete, checkable reason, testing breadth, instead of a vibe.
# Line 1 is elegant but defensive; line 2 repeats "boring" and
# blurs the mechanism. Line 0 stays.
BEST_INDEX = 0


def main() -> None:
    line = LINES[BEST_INDEX]
    assert 1 <= len(line) <= 140, len(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
