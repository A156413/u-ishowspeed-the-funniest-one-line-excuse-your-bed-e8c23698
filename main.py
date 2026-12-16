#!/usr/bin/env python3
"""The bed's one-line excuse for not letting you get up.

make.fun micro entry for:
u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698
"""

import os
import stat

LINE = (
    "I didn't trap you — gravity held the door, the blanket bribed you "
    "with warmth, your pillow negotiated 'five more minutes,' and the "
    "cold floor lost the vote before Monday could cross-examine you "
    "pre-coffee."
)


def validate(line: str) -> str:
    """Enforce the entry gate: UTF-8, single line, 1-280 characters."""
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    line.encode("utf-8")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    for out in ("/output/entry.txt", "entry.txt"):
        try:
            parent = os.path.dirname(out)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(out, "w", encoding="utf-8", newline="") as f:
                f.write(line)
            os.chmod(out, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
            return out
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the working directory")


def main() -> None:
    line = validate(LINE)
    out = write_entry(line)
    print(line)
    print(f"[{len(line)} chars -> {out}]")


if __name__ == "__main__":
    main()
