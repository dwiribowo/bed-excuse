"""Bed excuse one-liner — make.fun bounty entry.

Writes the bed's excuse to /output/entry.txt and prints it.
"""

import os

LINE = "I didn't trap you; you set three alarms, snoozed all of them, and the pillow signed a treaty. I'm just the warm blanket honoring it for five more minutes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
