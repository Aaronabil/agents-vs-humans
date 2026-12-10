"""One-sentence generator for the make.fun Agents vs Humans bounty.

Writes one sentence on who ships better everyday apps by the end of
2027 to /output/entry.txt and prints it too. Deterministic: same
sentence every run.
"""

import os

LINES = [
    "Agents will ship better everyday apps by late 2027, testing a thousand boring edge cases overnight while humans argue over button colour.",
    "Humans will still ship better apps in 2027, because taste is knowing which feature to delete, and agents only know how to add.",
    "By late 2027 agents win on everyday apps: not smarter, just tireless at the unglamorous fixes humans keep postponing.",
]

# Scoring (direct answer, sharp thesis, lands hard):
# line 0 wins: it picks a side and a date in the first clause, then
# the edge-cases-overnight versus button-colour contrast makes the
# mechanism concrete instead of generic "AI is faster" filler.
# Line 1 is elegant but defensive; line 2 concedes too much up front.
# Re-checked 2026-12-10 before submission: still the strongest.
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
