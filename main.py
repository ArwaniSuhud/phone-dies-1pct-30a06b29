#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt (1-140 characters).
"""

import os

LINE = (
    "My phone died at 1% mid-text, so my last words are 'brb charging', "
    "sent from a phone that is now just a mirror."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"line is {len(text)} characters, must be 1-140")
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
