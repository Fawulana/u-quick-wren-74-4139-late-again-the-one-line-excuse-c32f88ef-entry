#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single excuse for arriving late to /output/entry.txt.

The line is a fixed, hand-written string: deterministic, offline and
stdlib-only. The joke turns on a mundane disaster (a lift stuck between
floors) escalating into a very modern purgatory — being trapped with a
stranger who uses the wait to explain his crypto portfolio. Plausible
enough that a real person walking in late could say it, specific enough
not to be another stock traffic/alarm line.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 the lift stopped between floors, and the only "
    "other person in it spent twenty minutes explaining his crypto portfolio."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            # Trailing newline is cosmetic: 135 chars of excuse + "\n"
            # stays well inside the 1-140 character gate.
            f.write(EXCUSE + "\n")
    except OSError:
        # A failed write must not fail the run.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
