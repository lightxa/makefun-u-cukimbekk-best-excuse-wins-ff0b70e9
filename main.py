"""Best Excuse Wins: write one killer excuse line to /output/entry.txt.

Pure stdlib, deterministic, no network. The line is a single sentence:
one concrete incident, deadpan voice, the turn lands in the last words.
"""

import os

LINE = (
    "I was ready to submit when my toddler hit undo forty-seven times "
    "and I watched my whole afternoon unwrite itself."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140 or not text.strip():
        raise SystemExit("entry line fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
