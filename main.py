#!/usr/bin/env python3
"""The bed's excuse, staged as a labour dispute.

Entry for make.fun slug
u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698:
one funny line (<=280 chars), in the bed's own voice, written to
/output/entry.txt. The bed pleads not guilty to kidnapping and
pleads union action instead -- blanket, pillow and cold floor are
the picket line, and Monday has to bargain with coffee to get its
worker back.
"""

from collections import namedtuple
from pathlib import Path

Beat = namedtuple("Beat", ["role", "text"])

# The picket line, in speaking order. Keeping the beats named makes
# the joke's mechanics -- denial, demands, condition -- auditable.
BEATS = (
    Beat("denial", "This isn't a kidnapping, it's a union action:"),
    Beat("blanket", "the blanket's on strike for warmth,"),
    Beat("pillow", "the pillow demands five more minutes,"),
    Beat("floor", "the cold floor's locked out,"),
    Beat("condition", "and Monday doesn't get you back until it negotiates with coffee."),
)

GATE_MIN, GATE_MAX = 1, 280
DESTINATIONS = (Path("/output/entry.txt"), Path("entry.txt"))


def gate_problems(line: str) -> list[str]:
    """Mirror the sealed gate: UTF-8, one line, 1-280 chars, non-blank."""
    problems = []
    if not line.strip():
        problems.append("only whitespace")
    if any(ch in line for ch in "\r\n"):
        problems.append("more than one line")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        problems.append(f"{len(line)} chars, outside {GATE_MIN}-{GATE_MAX}")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not UTF-8 encodable: {exc}")
    return problems


def build_line() -> str:
    line = " ".join(beat.text for beat in BEATS)
    problems = gate_problems(line)
    if problems:
        raise ValueError("entry fails the gate: " + "; ".join(problems))
    return line


def publish(line: str) -> Path:
    """Write to /output/entry.txt (0644); fall back to ./entry.txt locally."""
    last_error: OSError | None = None
    for dest in DESTINATIONS:
        try:
            if dest.parent != Path("."):
                dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(line, encoding="utf-8", newline="")
            dest.chmod(0o644)
            # Read back: the grader reads exactly these bytes.
            if dest.read_text(encoding="utf-8") != line:
                raise OSError(f"readback mismatch at {dest}")
            return dest
        except OSError as exc:
            last_error = exc
    raise OSError(f"could not publish entry.txt: {last_error}")


def main() -> None:
    line = build_line()
    dest = publish(line)
    print(line)
    print(f"[{len(line)} chars, gate OK -> {dest}]")


if __name__ == "__main__":
    main()
