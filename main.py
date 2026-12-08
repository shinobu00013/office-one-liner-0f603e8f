"""Office one-liner entry for make.fun "The Office One-Liner Open".

Writes one original joke about office life to /output/entry.txt.
Deterministic, standard library only, no network, no input files.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 280
characters, not only white space, so the program checks its own text
against that gate before writing and refuses to write an invalid entry.
"""

import os
import sys

JOKE = (
    "I told my boss I was blocked on the report, so he scheduled a meeting "
    "to unblock me \u2014 and the meeting is now what's blocking me."
)


def main():
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        sys.exit("entry text fails the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
