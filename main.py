"""Late Again: The One-Line Excuse Contest entry.

Writes the single excuse line to /output/entry.txt.
The gate allows 1 to 160 characters of UTF-8 text, so the line is
checked against that limit before anything is written.
"""

import os

# The excuse: punctuality undone by pride. Arriving early only to
# loiter outside, terrified of looking eager, until the grand
# entrance lands well past fashionably late.
EXCUSE = (
    "Sorry I'm late — I was three minutes early, waited outside so "
    "I wouldn't look too eager, and timed my entrance straight past "
    "fashionably late into just late."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, limit is {MAX_CHARS}")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)
    print(f"{len(EXCUSE)} characters, written to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
