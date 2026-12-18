"""Cat's Out-of-Office entry.

Writes one short auto-reply line to /output/entry.txt.
The angle: the suitcase is the cat's favorite box, stolen by its human.
"""

import os

LINE = (
    "Out of office: my human is on vacation with my favorite box, "
    "stuffed with shirts. They call it luggage. I call it theft. "
    "Replies resume when my can-opener returns."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
