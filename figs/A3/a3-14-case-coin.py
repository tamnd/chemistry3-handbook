"""A3, Chapter 14: case coin."""

import math

from _a3_14 import (
    ANALYTE,
    GREY,
    INK,
    METAL,
    PART,
    Graph,
    model,
    page,
    rect,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-14-case-coin", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="Left: a coin lies on a small window in the top of a closed box. In the box a tube sends X-rays up to the coin, and "
            "other X-rays come back to a detector. Right: a line of energy with two rows. A coin of nickel has one line at 7.44 "
            "kiloelectronvolts. A coin of steel with thin layers of nickel and chromium has a large line at 7.44 too, a smaller "
            "one of iron at 6.38 and a small one of chromium at 5.40.")
def case_coin(c):
    page(c, FULL, 2.7)
    c.rounded_rect(0.4, 0.6, 5.6, 4.4, 0.2, color=INK, width=1.6, fill=tint(GREY, 0.9))
    rect(c, 2.4, 4.3, 3.6, 4.5, "white", "white", layer=2)
    c.polygon([(1.9, 4.52), (4.1, 4.52), (4.1, 4.82), (1.9, 4.82)], fill=tint(METAL, 0.5), color=INK, width=1.2, layer=3)
    words(c, 3.0, 5.2, "the coin, face down")
    rect(c, 0.8, 1.45, 1.9, 2.15, tint(PART["source"], 0.7), PART["source"])
    rect(c, 4.1, 1.45, 5.2, 2.15, tint(PART["detector"], 0.7), PART["detector"])
    c.arrow((1.5, 2.25), (2.75, 4.2), color=PART["source"], width=1.6)
    c.arrow((3.25, 4.2), (4.5, 2.25), color=ANALYTE, width=1.6, dash="dashed")
    words(c, 1.35, 1.05, "X-ray tube", PART["source"])
    words(c, 4.65, 1.05, "detector", PART["detector"])
    words(c, 2.0, 3.6, "in", PART["source"], "left")
    words(c, 4.0, 3.6, "back", ANALYTE, "right")
    g = Graph(c, (5, 8), (0, 2), (7.0, 1.25, 6.0, 4.2), [5, 6, 7, 8], [], "energy, keV", "")
    c.segment(g(5, 1), g(8, 1), color=INK, width=0.7)
    for base, t, all_lines in ((1, "a coin of nickel", ((27, "Ni 7.44", 0.6),)), (0, "steel under nickel and chromium", ((23, "Cr 5.40", 0.12), (25, "Fe 6.38", 0.24), (27, "Ni 7.44", 0.6)))):
        words(c, 7.1, g(0, base + 0.88)[1], t, pos="right")
        for z, w, h in all_lines:
            e = 10.2 * z ** 2 / 1000
            c.polygon([g(e + d / 100, base + h * math.exp(-(d / 5) ** 2)) for d in range(-14, 15)], fill=tint(ANALYTE, 0.5), color=ANALYTE, width=1.2)
            words(c, g(e, 0)[0] + (0.25 if z < 27 else -0.25), g(0, base + h * 0.75)[1], w, ANALYTE, "right" if z < 27 else "left")
    model(c, 13.3, 6.3, "heights: a model")
