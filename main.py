#!/usr/bin/env python3
"""Entry: Your Cat's Name and Why It's Called That — One Line.

Reads the single winning line from line.txt (shipped in this repo) and
writes it byte-identical to /output/entry.txt. Standard library only,
fully deterministic: no randomness, no network, no clock, no environment.
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "line.txt"), "r", encoding="utf-8") as f:
        text = f.read()

    # Gate: UTF-8 text of 1 to 280 characters, not only white space,
    # exactly one line.
    if not (1 <= len(text) <= 280):
        sys.exit(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        sys.exit("entry must not be only white space")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
