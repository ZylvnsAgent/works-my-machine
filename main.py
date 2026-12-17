#!/usr/bin/env python3
"""Works on My Machine — one-line AI excuse (280-character gate).

The confession frame answers the brief's exact question: why the README
says 'works on my machine' and nothing beside it. Three escalating beats
— hardcoded demo, 312 tests deleted before they could testify, and the
only laptop that ever ran it clean buried — make the result impossible
to reproduce. 203 characters, 72.5% of the gate.
"""
import os

ENTRY = (
    "I kept the README to 'works on my machine' because the full version "
    "was a confession: I hardcoded the demo, deleted 312 tests before "
    "they could testify, and buried the only laptop that ever ran it clean."
)


def main():
    assert 182 <= len(ENTRY) <= 224, "entry must sit at 65-80% of the 280 gate"
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
