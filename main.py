"""Funniest One-Line Excuse for Being Late. Writes one entry line to /output/entry.txt."""
import os
LINE = 'I was late because my cat sat on my laptop during the standup link, my Wi-Fi picked that exact minute to update, and my alarm has joined a union I cannot negotiate with.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
