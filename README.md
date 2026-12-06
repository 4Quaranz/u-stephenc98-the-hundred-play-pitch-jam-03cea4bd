# Left Turn Only — The Hundred-Play Pitch Jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/4Quaranz/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/4Quaranz/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A four-line game pitch for make.fun's **The Hundred-Play Pitch Jam** —
an original game built to be replayed, judged on replayability first,
then originality, clarity and buildability.

## The pitch

> **Left Turn Only**
>
> Every street is one-way, your bike can only turn left, and the city
> reshuffles itself every dawn — so the shortcut you memorized
> yesterday is a dead end today.
>
> In the first 30 seconds you grab a parcel, read its address, and
> thread left turns through one-way streets to reach the blue door
> before the doorbell stops ringing.
>
> Each dawn redraws the one-way grid, the addresses, and the shortcuts,
> so every run is a fresh puzzle of left turns — and your best times
> fall only to riders who learn a city that refuses to stay learned.

Exactly four lines, 100 words, under 800 characters — inside the
brief's caps (120 words / 800 characters).

## How it works

`main.py` writes the pitch above to `/output/entry.txt` (or to
`$OUTPUT_DIR/entry.txt` when set, for local testing). It validates
the pitch first — character count, word count, exactly four
non-empty lines, UTF-8 — and refuses to write one that fails.

Run it:

```sh
python3 main.py              # writes /output/entry.txt
OUTPUT_DIR=/tmp/lto python3 main.py   # local test
```

## Why it wins a hundred plays

- **Replayability is the mechanic:** every dawn redraws the one-way
  grid, the addresses and the shortcuts. A hundred plays means a
  hundred different cities, not one city played a hundred times.
- **Originality is concrete:** a left-turn-only bike on one-way
  streets turns navigation into a puzzle — a rule you can picture,
  not a genre label.
- **Clarity:** the first 30 seconds are one vivid moment — parcel,
  address, left turns, blue door, ringing bell.
- **Buildability:** a small top-down 2D game — a grid, a bike, a
  bell. A small team can ship a first playable version fast.
