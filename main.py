#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You -- make.fun entry.

Writes one line, at most 199 characters: the performance review a
houseplant would give its caretaker, in the plant's own voice.
Deterministic: fixed text, standard library only, no network, no clock,
no randomness, no environment reads.

The line won a blind local-judge tournament (pairs judged in both
orders, rubric: plant voice first, then comic timing, originality,
economy): 12 variants drafted from different angles, 5 finalists
duel-tested, champion beats every rival in both orders. Its edge is
the formal review format -- a plant doing HR paperwork on its human --
with a triplet of specific neglects and the punch word last. The line
is 149 characters, inside the 199-character cap.
"""

ENTRY = (
    "Performance review, Q4: waters me like a rumor, moves me toward "
    "the sun like a punishment, and still introduces me as 'basically "
    "thriving.' I am not."
)

# Competition gate: /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not only white space.
assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
assert ENTRY.strip(), "entry must not be only white space"


import os


def main():
    # Guarantee the output file is world-readable (0644) whatever umask
    # the sandbox starts with; this only sets the process umask, it never
    # touches /output itself or chmods anything.
    os.umask(0o022)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d bytes)" % len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
