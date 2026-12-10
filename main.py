#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes an original DIY inspired-by home perfume recipe,
built from the scent's public notes, to /output/entry.txt.
"""

import os

RECIPE = (
    "DIY amber-floral perfume inspired by Baccarat Rouge 540's public "
    "notes — an original home blend, not the commercial formula.\n"
    "Materials: perfumer's alcohol, amber spray bottle, droppers; "
    "saffron tincture, jasmine absolute 10%, amberwood accord, synthetic "
    "ambergris accord, fir balsam, cedarwood oil, ethyl maltol "
    "(sugar-cane sweetness) solution, ambroxan solution, oakmoss 10%.\n"
    "For 10 ml concentrate, blend base first: ambroxan 2.0 ml, "
    "amberwood 1.5, ambergris 1.0, ethyl maltol 1.2, fir balsam 0.5, "
    "cedarwood 0.5, oakmoss 0.3; then heart: jasmine 1.0; top last: "
    "saffron 2.0. Swirl after each addition.\n"
    "Dilute to wearable strength: 20% concentrate in alcohol "
    "(2 ml + 8 ml for a 10 ml spray).\n"
    "Macerate sealed, dark and cool for 2-4 weeks, shaking every few "
    "days; the saffron-sugar glow rounds out in week two.\n"
    "Apply 1-2 sprays to pulse points (it projects); store upright "
    "away from heat and light; patch-test first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
