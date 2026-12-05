#!/usr/bin/env python3
"""One Emoji for the Market Today — 6 December 2026.

The market today: Bitcoin fell to about $42,000, down roughly 17% in
24 hours to its lowest since January 2024; the Fear and Greed Index
reads 9 (extreme fear); more than $4 billion in leveraged positions
were liquidated; and a rumour spread that a Satoshi-era wallet moved
50 BTC for the first time in about 17 years.

The pick: the ghost. The original ghost woke up, and the whole market
got haunted.

This program writes exactly one emoji, and nothing else, to
/output/entry.txt — no words, no newline, no extra characters.
"""

import os

EMOJI = "\U0001F47B"  # 👻 GHOST

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)


if __name__ == "__main__":
    main()
