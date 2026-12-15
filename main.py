"""Missed the 9 AM call — one excuse line to /output/entry.txt."""

import os

# No alarm/traffic clichés: punctual, prepared, and in the wrong room.
LINE = (
    "Sorry I missed the 9am — I was awake, dressed, and waiting in "
    "last week's meeting link like a loyal ghost."
)
LIMIT = 120  # competition gate: 1-120 characters


def main() -> None:
    # Gate check before writing: non-blank and inside the character limit.
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
