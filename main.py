"""Houseplant's one-line complaint after a week without water (<=160 chars)."""

import os

ENTRY = (
    "Day 7 without water and my soil has filed for divorce. "
    "I didn't survive the move to this windowsill to die like a decorative cactus."
)


def main():
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
