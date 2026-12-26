"""M1, Chapter 9, fig:cop-three-pairs. Three measured pairs in the square diagram."""

from _m1_09 import (
    ANHYDRIDE,
    GREY,
    ITACONATE,
    ONE,
    STYRENE,
    THREE,
    TWO,
    curve,
    page,
    square,
    words,
)
from chb.figlib import FULL, figure


@figure("m1-09-three-pairs", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Three curves in the square diagram. Methyl methacrylate with dibutyl itaconate stays above the diagonal. Styrene with methyl methacrylate crosses it in the middle and lies near it. Maleic anhydride with styrene is almost a level line at one half.")
def three_pairs(c):
    page(c, FULL, 3.2)
    f = square(c, (1.5, 1.25, 7.0, 6.75), "share of monomer 1 in the mixture", "share of monomer 1 in the chain")
    for k, (pair, colour, dash, a, b, want) in enumerate(((ITACONATE, ONE, "solid", "methyl methacrylate", "with dibutyl itaconate", "3.53 and 0.38"), (STYRENE, TWO, "dashdotted", "styrene", "with methyl methacrylate", "0.44 and 0.44"), (ANHYDRIDE, THREE, "dashed", "maleic anhydride", "with styrene", "0.01 and 0.02"))):
        curve(c, f, *pair, colour=colour, dash=dash)
        y = 6.1 - 1.75 * k
        c.segment((7.5, y), (8.2, y), color=colour, width=1.9, dash=dash)
        words(c, 8.4, y, a, pos="right", colour=colour)
        words(c, 8.4, y - 0.42, b, pos="right")
        words(c, 8.4, y - 0.84, want, pos="right", colour=GREY)
