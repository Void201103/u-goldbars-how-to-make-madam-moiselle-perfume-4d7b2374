#!/usr/bin/env python3
"""Madam Moiselle (inspired-by) DIY perfume recipe.

Writes one short recipe (279 characters, within the 1-280 gate) to
/output/entry.txt. The text is a fixed constant: the program is fully
deterministic and prints the same bytes on every run.

Recipe design (see STRATEGY.md):
- All 14 public notes, each with its own drop count, in the classic
  top/heart/base pyramid: top 12, heart 10, base 9 = 31 drops (~1.5 ml)
  in 8.5 ml alcohol, i.e. a ~15% EDP in a 10 ml bottle.
- Maceration: 4 weeks in the dark, shake, filter.
- Safety: patch-test, citrus phototoxicity (bergamot/orange), flammable.
"""

import os

ENTRY = (
    "Madam Moiselle DIY: 8.5ml alcohol+31drops. "
    "Top orange4 mandarin3 bergamot3 orange blossom2; "
    "heart Turkish rose3 jasmine3 ylang ylang2 mimosa2; "
    "base patchouli2 white musk2 vanilla2 vetiver1 tonka1 opoponax1. "
    "4wks dark, shake, filter. "
    "Patch-test; citrus raises sun risk; flammable."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, so the file must
    # hold exactly the 279 characters of the recipe.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
