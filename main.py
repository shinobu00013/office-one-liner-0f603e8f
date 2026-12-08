"""Office one-liner entry for make.fun "The Office One-Liner Open".

Writes one original joke about office life to /output/entry.txt.
Deterministic, standard library only, no network, no input files.
"""

import os

JOKE = (
    "I told my boss I was blocked on the report, so he scheduled a meeting "
    "to unblock me \u2014 and the meeting is now what's blocking me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
