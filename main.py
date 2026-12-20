"""Funniest one-line alarm clock review.

Writes the single review line to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1 to 140 characters.
"""

import os

REVIEW = (
    "★★★★☆ Its battery backup outlived a blackout just to betray me "
    "at dawn: loyal, merciless, fully charged."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 140, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
