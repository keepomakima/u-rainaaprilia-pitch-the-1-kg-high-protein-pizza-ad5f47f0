"""make.fun entry: Pitch the 1 kg High-Protein Pizza.

Writes one pitch text to /output/entry.txt: the case for a 1 kg
high-protein pizza recipe. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject throughout: every sentence is about this 1 kg
   high-protein pizza -- no other dish, no detour.
2. Protein made concrete and checkable: every load-bearing ingredient
   carries its grams (200 g flour + 200 g Greek yogurt dough,
   150 g mozzarella, 200 g chicken), and the grams add up to the
   headline: dough ~40 g + sauce ~1 g + mozzarella ~33 g +
   chicken ~62 g + parmesan ~11 g = ~147 g, claimed as 150 g.
   Total weight ~1 kg (400 g dough + 120 g sauce + 150 g cheese +
   200 g chicken + parmesan/spinach to a kilo).
3. Sells the eating: blistered crust, cheese that pulls in strings,
   chicken charred at the edges -- craving first, numbers second.
4. Practical: home oven, 250 degrees, 12 minutes, shop-bought
   ingredients, steps in order, no rising time to wait for.
5. Economy: 470 characters, one voice (a cook talking to a cook),
   "One kilo, one tray, one sitting" as the close.
"""

import os
import sys

TEXT = "Tonight, in your oven: a whole kilo of pizza with 150 grams of protein in it. Mix 200 grams of flour with 200 grams of Greek yogurt \u2014 that's your dough, no waiting for it to rise. Spread 120 grams of tomato sauce, scatter 150 grams of mozzarella, lay on 200 grams of chicken, finish with parmesan. Twelve minutes at 250 degrees. The crust comes out blistered, the cheese pulls in strings, the chicken chars at the edges. One kilo, one tray, one sitting. Bake it tonight."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_text_file(path: str, text: str) -> None:
    # Write the text exactly as given (no trailing newline added).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    write_text_file(path, text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
