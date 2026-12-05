#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the ghost (U+1F47B).
The emoji is built from its codepoint so the entry is explicit about
what it emits, and a small validation helper guards the single-glyph
invariant before anything is written.
"""

import hashlib
import os

GHOST_CODEPOINT = 0x1F47B


def ghost_emoji():
    """Return the ghost emoji built from its codepoint."""
    return chr(GHOST_CODEPOINT)


def validate_single_emoji(text):
    """Return True only when text is exactly one non-ASCII character."""
    return len(text) == 1 and ord(text) > 127


def write_entry(text):
    """Validate the single-emoji invariant, then write it out."""
    if not validate_single_emoji(text):
        raise ValueError("entry must be exactly one emoji")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    emoji = ghost_emoji()
    write_entry(emoji)
    digest = hashlib.md5(emoji.encode("utf-8")).hexdigest()
    print(f"wrote 1 emoji, md5={digest}")


if __name__ == "__main__":
    main()
