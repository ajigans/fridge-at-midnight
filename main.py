"""One line about opening the fridge at midnight, written to /output/entry.txt."""

import os

LINE = (
    "Opening the fridge at midnight turns it into a tiny courtroom, "
    "where the leftover rice has had all day to prepare its testimony against me."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 280, "the entry must fit the 280-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
