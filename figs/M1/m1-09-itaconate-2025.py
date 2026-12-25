"""M1, Chapter 9, fig:cop-itaconate-2025. One pair of monomers, two published curves."""

from _m1_09 import GREY, ITACONATE, ONE, TWO, curve, page, square, words
from chb.figlib import FULL, figure


@figure("m1-09-itaconate-2025", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two curves in the square diagram for methyl methacrylate with dibutyl itaconate. The one of 2025 at 70 degrees lies high above the diagonal. The one of the earlier work at 50 degrees lies near it.")
def itaconate_2025(c):
    page(c, FULL, 3.1)
    f = square(c, (1.5, 1.25, 6.9, 6.65), "share of methyl methacrylate in the mixture", "share in the chain")
    curve(c, f, *ITACONATE)
    curve(c, f, 1.33, 0.71, colour=TWO, dash="dashed")
    for y, colour, dash, a, b, d in ((5.9, ONE, "solid", "2025, 70 °C: 3.53 and 0.38", "a step back is counted", 0), (4.3, TWO, "dashed", "earlier, 50 °C: 1.33 and 0.71", "no step back", 0)):
        c.segment((7.4, y), (8.0, y), color=colour, width=1.9, dash=dash)
        words(c, 8.2, y, a, pos="right", colour=colour)
        words(c, 8.2, y - 0.45, b, pos="right")
    words(c, 7.4, 2.4, "half and half in the mixture:", pos="right", colour=GREY)
    words(c, 7.4, 1.95, "0.77 or 0.58 in the chain", pos="right", colour=GREY)
