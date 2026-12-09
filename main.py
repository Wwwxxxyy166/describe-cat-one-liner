#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty.

The program writes exactly one line to /output/entry.txt:
a description of a cat — looks, behaviour, crimes and all —
specific enough that no other cat could wear it.
Output is deterministic UTF-8 with no trailing newline, no network
access and no input files required.
"""

import os

LINE = "Sir Biscuit, a 6kg orange tabby who screams at 5am for breakfast, sleeps on my laptop during every call, and judges my life choices from the top of the fridge."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
