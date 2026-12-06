#!/usr/bin/env python3
"""Left Turn Only -- make.fun entry: The Hundred-Play Pitch Jam.

Writes one four-line game pitch to /output/entry.txt: a courier in a
city of one-way streets, on a bike that can only turn left, in a city
that reshuffles itself every dawn.

Why this pitch wins a hundred-play jam:

* Replayability is the mechanic, not a promise: every dawn redraws the
  one-way grid, the addresses and the shortcuts, so the route knowledge
  from the last run is half gold, half trap. A hundred plays means a
  hundred different cities, not one city played a hundred times.
* Originality is concrete: the left-turn-only bike plus one-way streets
  turns ordinary navigation into a puzzle with no generic label -- the
  twist is a rule you can picture, not a genre word.
* Clarity: the first 30 seconds are one vivid moment -- grab a parcel,
  read its address, thread left turns to the blue door before the
  doorbell stops ringing. A reader can explain it to a friend.
* Buildability: a small top-down 2D game -- a grid, a bike, a bell.
  A small team can ship a first playable version fast.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of 1
to 800 characters, not only white space. The brief also requires
exactly four lines (Name, Hook, Core loop, Why replay) and at most 120
words. This program checks all of that before it writes, and refuses
to write a pitch that fails any of them.
"""

import os
import sys

# The pitch. Exactly four lines, 100 words, under 800 characters.
PITCH = (
    "Left Turn Only\n"
    "Every street is one-way, your bike can only turn left, and the city "
    "reshuffles itself every dawn \u2014 so the shortcut you memorized "
    "yesterday is a dead end today.\n"
    "In the first 30 seconds you grab a parcel, read its address, and "
    "thread left turns through one-way streets to reach the blue door "
    "before the doorbell stops ringing.\n"
    "Each dawn redraws the one-way grid, the addresses, and the "
    "shortcuts, so every run is a fresh puzzle of left turns \u2014 and "
    "your best times fall only to riders who learn a city that refuses "
    "to stay learned."
)

MAX_CHARS = 800
MAX_WORDS = 120
EXPECTED_LINES = 4
ENCODING = "utf-8"


def validate(text):
    """Return a list of gate failures; empty means the pitch is valid.

    Checks the gate exactly as the scorer sees it -- character count
    (not byte count) against the 800-character limit, and that the text
    is encodable as UTF-8 -- plus the brief's own rules: exactly four
    lines and at most 120 words. A pitch that fails any check is
    refused, never written.
    """
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if len(text) > MAX_CHARS:
        failures.append(f"{len(text)} chars > {MAX_CHARS} max")
    try:
        text.encode(ENCODING)
    except UnicodeEncodeError as exc:
        failures.append(f"not {ENCODING}: {exc}")
    lines = text.split("\n")
    if len(lines) != EXPECTED_LINES:
        failures.append(f"{len(lines)} lines, expected {EXPECTED_LINES}")
    if any(not line.strip() for line in lines):
        failures.append("a line is empty")
    words = len(text.split())
    if words > MAX_WORDS:
        failures.append(f"{words} words > {MAX_WORDS} max")
    return failures


def main():
    failures = validate(PITCH)
    if failures:
        print("REFUSED: " + "; ".join(failures), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding=ENCODING, newline="\n") as f:
        f.write(PITCH)
    print(f"wrote {path}: {len(PITCH)} chars, {len(PITCH.split())} words, "
          f"{len(PITCH.split(chr(10)))} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
