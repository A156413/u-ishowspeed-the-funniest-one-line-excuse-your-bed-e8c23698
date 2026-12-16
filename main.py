#!/usr/bin/env python3
"""The bed's one-line excuse for not letting you get up."""

import os

LINE = (
    "In my defense, I didn't trap you: gravity, a warm blanket, "
    "and your pillow whispering 'five more minutes' formed a union, the "
    "floor was cold and unrepresented, and Monday wanted to cross-examine "
    "you before coffee."
)


def validate(line: str) -> str:
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    line = validate(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        # Local run outside the harness: fall back to ./entry.txt
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    print(line)
    print(f"[{len(line)} chars]")


if __name__ == "__main__":
    main()
