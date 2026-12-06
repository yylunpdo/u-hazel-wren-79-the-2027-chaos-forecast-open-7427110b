"""2027 Chaos Forecast: write the one-line forecast entry (stdlib only)."""
import os

LINE = "2027: a coffee costs $11, and the barista apologizes like it's your fault for being thirsty."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == LINE, "entry.txt does not match the forecast line"
    assert "$11" in written and "barista" in written
    print(written)

if __name__ == "__main__":
    main()
