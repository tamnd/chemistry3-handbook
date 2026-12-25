"""M1, Chapter 9, fig:cop-points-of-one-paper. The ten runs at 90 degrees Celsius of Wakiuchi and others 2026, worked out from the table of masses, with the pair 0.485 and 0.418 of the paper."""

from _m1_09 import GREY, ONE, TWO, WARM, curve, dot, lines, page, square, words
from chb.figlib import FULL, figure

RUNS = ((0.499, 0.513), (0.719, 0.665), (0.966, 0.926), (0.773, 0.685), (0.510, 0.508), (0.235, 0.239), (0.023, 0.048), (0.250, 0.308), (0.487, 0.467), (0.493, 0.484))


@figure("m1-09-points-of-one-paper", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Ten measured points of styrene and methyl methacrylate at ninety degrees Celsius lie close to a curve that crosses the diagonal near the middle.")
def points_of_one_paper(c):
    page(c, FULL, 3.2)
    f = square(c, (1.5, 1.25, 7.0, 6.75), "share of styrene in the mixture", "share of styrene in the chain")
    curve(c, f, *WARM[90])
    for x, y in RUNS:
        dot(c, f(x, y), "open", TWO)
    dot(c, (7.75, 5.9), "open", TWO)
    words(c, 8.1, 5.9, "one run, 90 °C", pos="right")
    c.segment((7.5, 5.1), (8.0, 5.1), color=ONE, width=1.9)
    words(c, 8.1, 5.1, r"$r_1 = 0.485,\quad r_2 = 0.418$", pos="right")
    lines(c, 7.5, 3.9, ("the points are the masses", "of the paper, counted by us"), pos="right", colour=GREY)
