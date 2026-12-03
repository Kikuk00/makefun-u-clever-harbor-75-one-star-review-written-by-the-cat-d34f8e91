"""One-star review, written by the cat.

Writes a single short one-star review, in the voice of a house cat
reviewing its owner's work-from-home setup, to /output/entry.txt.
Deterministic: the same text on every run. Standard library only.
"""

import os

REVIEW = (
    "One star. He stole my chair, ignored me on every call, "
    "then blamed ME for the keyboard. Reminder: he works for me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
