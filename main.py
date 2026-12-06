"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single vivid, specific forecast line to entry.txt.
"""

import os

LINE = "2027: a coffee costs $11, and the barista apologizes like it's your fault for being thirsty."


def output_dir() -> str:
    """Return the output directory (env override, default /output)."""
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(output_dir(), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    verify(path)


def verify(path: str) -> str:
    """Read the entry back and check its key details; return it."""
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == LINE, "entry does not match the forecast line"
    assert "$11" in written, "entry must name the $11 coffee"
    assert "barista" in written, "entry must name the barista"
    return written


if __name__ == "__main__":
    main()
