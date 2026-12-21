#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""An excuse muttered by someone who slept through the alarm.

Dream logic does the work: the ringing arrived inside the dream
disguised as a fire truck, and a polite sleeper does the only
sensible thing -- rolls aside and lets the emergency pass. No dead
phone, no broken clock, just one believable image and a payoff.
"""

import os

MAX_CHARS = 140  # gate: entry.txt is 1..140 UTF-8 characters

EXCUSE = (
    "The alarm rang into my dream as a fire truck, so I rolled "
    "over, moved aside, and politely let it pass."
)


def excuse():
    """Validate the line, then hand it back for writing."""
    line = EXCUSE.strip()
    for needed in ("alarm", "dream", "fire truck", "politely"):
        if needed not in line:
            raise ValueError(f"the excuse lost its {needed!r}")
    if len(line.splitlines()) != 1:
        raise ValueError("one muttered line only")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"{len(line)} chars, gate is {MAX_CHARS}")
    return line


def main():
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(excuse() + "\n")
    print(f"{target}: {len(excuse())} chars")


if __name__ == "__main__":
    main()
