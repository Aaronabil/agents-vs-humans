"""One-sentence generator for the make.fun Agents vs Humans bounty.

Writes one sentence on who ships better everyday apps by the end of
2027 to /output/entry.txt and prints it too. Deterministic: same
sentence every run.
"""

import os

LINES = [
    "Agents will ship better everyday apps by late 2027, fixing the boring crashes at 3 a.m. while humans debate the icon.",
    "Humans still win in 2027: taste is deleting the feature, and agents have only learned how to add three more.",
    "By late 2027 agents win everyday apps, not by being brilliant, but by never postponing the unglamorous fixes.",
]

# Scoring (direct answer, sharp thesis, lands hard):
# line 0 wins: side and date up front, then 3 a.m. crashes versus
# debating the icon makes the mechanism concrete in one image.
# Line 1 is elegant but defensive; line 2 concedes the premise.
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
