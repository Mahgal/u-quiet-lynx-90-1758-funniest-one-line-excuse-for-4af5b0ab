#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — one-line entry writer.

Writes the competition entry (an excuse for being late, 169 chars)
to /output/entry.txt. Standard library only; the same input always gives the same output.
"""
import os
from pathlib import Path

ENTRY = "I was late because my cat sat on my laptop during the standup link, my Wi-Fi picked that exact minute to update, and my alarm has joined a union I cannot negotiate with."
LIMIT = 200


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
