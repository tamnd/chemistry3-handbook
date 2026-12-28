"""T3, Chapter 6, fig:nrj-where-the-heat-goes. The energy for one kilogram as bands, with the width to scale."""

from _t3 import ENERGY, WATER, page, words
from _t3_06 import bend, rect
from chb.figlib import FULL, figure

PART = [("warm", 1.25, ENERGY), ("stir", 0.29, WATER), ("pump", 0.10, WATER), ("part", 20.72, ENERGY), ("dry", 2.59, ENERGY)]


@figure("t3-06-where-the-heat-goes", size=(FULL, 3.0), kind="drawing",
        alt="A broad band of 24.9 megajoules comes from the left and divides into five. The broadest one, 20.7, goes to part. Dry "
            "has 2.59, warm 1.25, stir 0.29 and pump 0.1, a line as thin as a hair.")
def views(c):
    page(c, FULL, 3.0)
    per = 5.6
    total = sum(m for _, m, _ in PART)
    if round(total, 1) != 24.9:
        raise ValueError("the bands do not add up to 24.9 MJ")
    top = 3.6 + total / per / 2
    rect(c, 0.6, 3.6 - total / per / 2, 3.2, top, ENERGY, ENERGY, 0.45, 0.5)
    for (name, mj, ink), y in zip(PART, (6.85, 5.95, 5.2, 3.0, 0.65), strict=True):
        wide = mj / per
        bend(c, 3.2, top - wide / 2, 9.0, y, wide, ink)
        top -= wide
        words(c, 9.2, y, f"{name}", pos="right")
        words(c, 11.4, y, f"{mj:.2f} MJ" if name in ("warm", "stir", "dry") else f"{mj:.1f} MJ", pos="right")
    words(c, 1.9, 3.6, ["24.9 MJ", "for 1 kg"])
