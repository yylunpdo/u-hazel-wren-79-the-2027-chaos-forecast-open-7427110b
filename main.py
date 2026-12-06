"""The 2027 Chaos Forecast Open: how chaotic the 2027 economic crisis gets.

Writes a single line (at most 140 characters) to /output/entry.txt.
Pure stdlib, deterministic, no network, no clock, no model call.
"""

import os
from pathlib import Path

LINE = (
    "2027: a coffee costs $11, and the barista apologizes "
    "like it's your fault for being thirsty."
)


def main() -> None:
    line = LINE.strip()
    assert line, "empty line"
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 140, f"line length out of gate: {len(line)} chars"
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    # Self-check: what was written is exactly the one line, inside the gate.
    written = out.read_text(encoding="utf-8")
    assert written == line, "entry.txt does not match the line"
    assert "\n" not in written and 1 <= len(written) <= 140
    assert "$11" in written and "barista" in written


if __name__ == "__main__":
    main()
