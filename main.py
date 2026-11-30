#!/usr/bin/env python3
"""Entry for make.fun: One Word for Monday (u-jackxyz72).

Writes one word to /output/entry.txt: a replacement name for Monday.
The word is "Lumen" -- short for light, brisk, easy to say and remember,
and it slides into any sentence where Monday would go ("See you Lumen").
"""

import os

WORD = "Lumen"


def main() -> None:
    word = WORD.strip()
    if not 1 <= len(word) <= 20:
        raise SystemExit(f"word is {len(word)} chars, gate needs 1-20")
    if " " in word:
        raise SystemExit("entry must be a single word with no spaces")
    if not word.isalpha():
        # A replacement name must read as a name: letters only, no
        # digits or punctuation that would make it a code or a joke.
        raise SystemExit("entry must be letters only")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(word)
    print(f"wrote /output/entry.txt: {word!r} ({len(word)} chars)")


if __name__ == "__main__":
    main()
