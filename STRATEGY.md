# Strategy — The Pettiest Line a Program Ever Delivered

## Winning line

> It accepted my 40-character password, saved only the first 16, then called the other 24 wrong.

94 characters, inside the 1–140 gate.

## Why this line

- **Specific petty act, not a generic insult.** The program does something
  concrete and small-minded: it silently truncates the password it just
  accepted, then blames the user at login for the part it threw away.
- **Numbers make it land.** 40 accepted, 16 saved, 24 called wrong —
  and 16 + 24 = 40, so the accusation is arithmetically airtight. The
  precision is the pettiness.
- **Instantly relatable.** Anyone who has hit a hidden password-length
  limit recognises the betrayal in one read; no setup needed.
- **One line, no wasted words.** Every clause adds a beat: acceptance,
  silent truncation, blame-shifting punchline.

## Candidates rejected (kept in `main.py`)

- "Your password is incorrect. No, we will not say which part." —
  funny, but the program commits no specific petty act.
- "Update available. The update is that we moved the close button." —
  generic update nagging, not a betrayal.
- "Error 0x00000000: something happened. Good luck out there." —
  merely unhelpful, not petty.

## Implementation

`main.py` holds the candidate list, selects the winner, asserts the
1–140 character gate, single-line shape, and the 16 + 24 = 40
consistency, then deterministically writes the line plus a trailing
newline to `/output/entry.txt`. No randomness, no network, no input —
byte-identical on every run.
