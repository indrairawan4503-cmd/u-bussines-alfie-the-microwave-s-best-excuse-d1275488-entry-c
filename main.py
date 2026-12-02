#!/usr/bin/env python3
"""The Microwave's Best Excuse (variant C) — make.fun entry.

Writes the one-line excuse to /output/entry.txt first, then (best effort)
to entry.txt beside this script. Deterministic, no network, no secrets.
"""

import os

ENTRY = "I beeped, so I'm off the clock \u2014 the spinning is just me pacing while I figure out how to tell you your soup is still cold."


def main():
    # Gate self-check: 1-280 chars, one line, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars"
    assert "\n" not in text and text, "entry must be a single non-empty line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
