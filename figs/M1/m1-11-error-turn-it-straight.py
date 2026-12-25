"""M1, Chapter 11, fig:tac-error-turn. A wrong thought: somebody turns single bonds until all groups stand on one side. The figure is struck out."""

import math

from _m1_11 import GREY, WRONG, comb, cross, page, words
from chb.figlib import FULL, figure


@figure("m1-11-error-turn-it-straight", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left: a chain with groups on both sides and a curved arrow round one unit. An arrow leads to a chain with all groups on one side. A red cross lies over the arrow.")
def error_turn_it_straight(c):
    page(c, FULL, 2.3)
    xs = comb(c, 0.8, 3.0, "uduudud", step=0.75, high=0.6, r=0.16)
    t = [(xs[1] + 0.45 * math.cos(math.radians(a)), 3.0 + 0.28 * math.sin(math.radians(a))) for a in range(200, 500, 12)]
    c.path(t, color=GREY, width=1.3)
    c.arrow(t[-2], t[-1], color=GREY, width=1.3)
    c.arrow((6.2, 3.0), (7.6, 3.0), color="ink", width=1.6)
    cross(c, 6.85, 3.0, 0.42, width=2.4)
    comb(c, 8.3, 3.0, "uuuuuuu", step=0.75, high=0.6, r=0.16)
    words(c, 3.05, 1.4, "atactic")
    words(c, 10.55, 1.4, "isotactic")
    words(c, 6.73, 0.5, "“turn the bonds, and the groups come to one side”", colour=WRONG)
    words(c, 6.73, 5.2, "wrong", colour=WRONG)
