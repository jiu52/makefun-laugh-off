"""The One-Line Laugh-Off.

Writes one original single funny line to /output/entry.txt.
"""

import os

ENTRY = "My smart fridge sent me a breakup text because I only open it at 3 a.m. to stare inside and sigh."


def main():
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    if len(ENTRY) > 200:
        raise ValueError(f"Entry is too long: {len(ENTRY)} characters, must be <= 200")
    if len(ENTRY) < 10:
        raise ValueError(f"Entry is too short: {len(ENTRY)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
