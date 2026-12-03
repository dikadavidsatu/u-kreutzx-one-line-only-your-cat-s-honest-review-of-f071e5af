"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line cat review of its human to /output/entry.txt.
The line is a star review with a twist: the warm laptop keyboard is
the cat's bed, and the human is the rude guest who keeps sitting on
it and calling that "work". Concrete detail (heated keyboard bed),
genuine cat verdict, one tight sentence, no can-opener cliche.
"""

import os

ENTRY = (
    "Five stars for the heated keyboard bed; docked one because "
    "the human keeps sitting on my bed and calling it work."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-120")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
