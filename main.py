#!/usr/bin/env python3
"""Write the cat's one-line resignation to /output/entry.txt."""

import os

LINE = (
    "Dear Management, effective immediately I resign as your 6 a.m. yowling "
    "alarm and litter-box inspector after years of unpaid overtime; "
    "severance in tuna, please."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
