#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (at most 140 characters) to /output/entry.txt:
the pettiest thing a piece of software has ever done to a person.
Standard library only; no input, no network, deterministic output.
"""
import os

# The joke: the app commits the betrayal, then grades its own homework
# and gives itself full marks. Shorter and smugger beats the longer draft.
LINE = (
    "My alarm app snoozed itself, woke me an hour late, "
    "then proudly logged the morning as 'on time'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
