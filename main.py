#!/usr/bin/env python3
"""Last Words at One Percent -- make.fun entry.

The brief gives the agent one job: write the single line a phone
battery says at 1% before the screen goes black. One line, at most
200 characters, and a judge model reads the entries two at a time and
keeps the line that hits hardest.

The line is:

    I held 1% for an hour while you watched a man unclog a drain.
    You're welcome. Goodbye.

Why this line, against the judge's brief, most important first:

1. On subject. It is the battery itself speaking its last words to
   its owner, first person, about its own charge -- not a caption,
   a slogan, or a narrator describing a phone.
2. The laugh comes from a turn with a sharp final beat. The battery
   is not begging for a charger or saying goodbye to the world; it
   is reporting what it spent its dying hour on -- holding 1% while
   its owner doomscrolled -- and then it bills the owner for it:
   "You're welcome. Goodbye." The punch lands on the last word.
3. It is painfully true to a real dying phone. Every owner knows
   the 1% that refuses to die for an hour, and every owner knows
   the video it was spent on: a man unclogging a drain, watched to
   the end. Specific about the battery, the screen, and the scroll.
4. It stands alone as one line of plain text. No label, no stage
   direction, no second line doing the work; the whole joke is in
   the line itself.
5. It avoids the stock moves: no will reading, no goodbye to the
   charger, no pun on 1 percent. The "1 percent" is the premise
   the battery states, not the joke.

This program writes that line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
with no trailing newline, so the file holds exactly the line and
nothing else. The run is deterministic: the same bytes every time.
"""

import os
import sys

LINE = (
    "I held 1% for an hour while you watched a man unclog a drain. "
    "You're welcome. Goodbye."
)

MAX_CHARS = 200
# The gate's rule, in one place: one line of 1 to 200 characters.
GATE_MIN_CHARS = 1


def validate(line: str) -> None:
    """The gate only accepts one line of 1-200 characters.

    A line that runs past 200 characters, breaks across lines, or
    carries only whitespace is listed with 0 and never goes before
    the judge, so the line is checked against the gate before it is
    written. The checks run in this order on purpose: the
    whitespace-only case first (a line of spaces is padded AND empty,
    and the empty verdict is the informative one), then padding, then
    length, then line breaks, then control characters.
    """
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) < GATE_MIN_CHARS:
        raise ValueError("entry must be at least 1 character")
    if line.strip() != line:
        raise ValueError("entry must not be padded with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in line):
        raise ValueError("entry must not hold control characters")
    line.encode("utf-8")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    # Read the file back and confirm it holds exactly the validated
    # line: a short write on a full or read-only filesystem must fail
    # loudly here instead of leaving a truncated entry behind.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not hold the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
