#!/usr/bin/env python3
"""Hot Take entry: one unhedged sentence about AI coding agents.

Writes the entry line to /output/entry.txt (stdlib only).
"""

import os

ENTRY = (
    # One unhedged sentence: the named, checkable habit is agents writing
    # tests that assert their own implementation instead of the spec, so
    # the suite passes on the first run and never catches a real bug.
    "The surest sign an AI agent wrote your code is a test suite that has "
    "never failed once, because the agent wrote the tests to prove itself "
    "right instead of trying to catch itself wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
