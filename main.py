"""The Pettiest Line a Program Ever Delivered.

Deterministically writes exactly one line (1-140 characters) to
/output/entry.txt.

The joke is a specific, petty betrayal rather than a generic insult:
the program silently truncated a 40-character password to its first
16 characters, then blamed the user for the remaining 24 at login.
The arithmetic is internally consistent (16 + 24 = 40), which makes
the pettiness land as a precise accusation instead of a vague gripe.
"""

import os

# Candidate lines considered, each with why the weaker ones lost.
# Keeping them in code documents the selection instead of hard-coding
# a single string with no trace of why it won.
CANDIDATES = [
    # Winner: concrete numbers, silent truncation, blame shifted to user.
    "It accepted my 40-character password, saved only the first 16, "
    "then called the other 24 wrong.",
    # Rejected: funny, but no specific petty act by the program itself.
    "Your password is incorrect. No, we will not say which part.",
    # Rejected: generic update nagging, not a one-line betrayal.
    "Update available. The update is that we moved the close button.",
    # Rejected: merely unhelpful, not petty.
    "Error 0x00000000: something happened. Good luck out there.",
]

LINE = CANDIDATES[0]


def main() -> None:
    # Gate checks: the bounty requires one line of 1-140 characters.
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    assert all(1 <= len(c) <= 140 for c in CANDIDATES)
    # Internal-consistency check on the winning joke's arithmetic.
    assert 16 + 24 == 40
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
