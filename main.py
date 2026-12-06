#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (1-180 characters, UTF-8, one line).
"""

import os

ENTRY = "In 2027, an AI agent will buy 10,000 Bitcoin in a single trade — and push Bitcoin past $250,000 the same week."


def main() -> None:
    # Gate: the entry must be 1-180 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry violates length gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
