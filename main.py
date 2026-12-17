#!/usr/bin/env python3
"""Entry for the make.fun bounty "Works on My Machine: The Funniest One-Line AI Excuse"."""

import os

ENTRY = "I wrote 'works on my machine' after testing it in my context window, where every missing library existed, all tests passed, and nobody asked for logs."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
