#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

Reads the winning one-liner from line.txt (next to this file) and writes
it byte-identical to /output/entry.txt.

Standard library only. Deterministic: no randomness, no network, no clock.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "line.txt")
    output_path = "/output/entry.txt"

    with open(source_path, "rb") as f:
        raw = f.read()

    text = raw.decode("utf-8")

    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range 1-280"
    assert text.strip(), "entry must not be only whitespace"
    # Gate: exactly one line. The em dash in the text is UTF-8 (3 bytes),
    # so the line is 78 characters but 80 bytes; both are checked by the
    # byte-identical write below, not by re-encoding the decoded text.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(raw)

    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
