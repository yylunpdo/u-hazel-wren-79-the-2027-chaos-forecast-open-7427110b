#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single forecast line to entry.txt in the output directory
(OUTPUT_DIR, default /output), then reads it back to verify it.
Python standard library only — no dependencies.
"""

import os

FORECAST = "2027: a coffee costs $11, and the barista apologizes like it's your fault for being thirsty."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")

    # Self-check: read the file back and confirm the entry survived intact.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == FORECAST, "entry.txt does not match the forecast"
    assert "$11" in written, "missing price in entry"
    assert "barista" in written, "missing barista in entry"
    print(written)


if __name__ == "__main__":
    main()
