"""Entry for make.fun competition: Missed the 9 AM Call? Best One-Line Excuse Wins."""

ENTRY = "Sorry I missed the 9am — I was awake, dressed, and waiting in last week's meeting link like a loyal ghost."
MAX_CHARS = 120


def validate():
    if not ENTRY.strip():
        raise ValueError("Entry must not be only white space")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(ENTRY)}")


def main():
    import os

    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
