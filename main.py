#!/usr/bin/env python3
"""One-line excuse for forgetting — entry generator."""

import os

LINE = (
    "I didn't forget your birthday; I remembered it three weeks early, "
    "panicked, bought a card, and hid it so well that now we're both "
    "waiting for it to turn up."
)


def main() -> None:
    # Exactly 1 line, 30 words, 3 weeks early, 1 missing card.
    assert "\n" not in LINE and len(LINE.split()) == 30
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
