"""T6, Chapter 3, fig:sel-three-views-middle. The middle product as a slice that gets darker, as molecules that change twice, and as a hill. First order, the second step with a tenth of the speed."""

import math

from _t6 import B, GREY, curve, mark, mol, page, plot, rect, says, scatter, words
from _t6_03 import BEST, COAL, coal, hillt, same, slice_

from chb.figlib import FULL, figure


@figure("t6-03-three-views-middle", size=(FULL, 3.4), kind="three-views",
        alt="Three rows. Above, three slices: pale bread, brown toast, black coal. In the middle, three boxes with 20 molecules: at "
            "the start all are A, at the best time 2 are A, 15 are B and 3 are C, and later there is no A, 8 are B and 12 are C. "
            "Below, a curve of B that rises to a top and falls slowly.")
def views(c):
    page(c, FULL, 3.4)
    xs = (3.4, 7.2, 11.0)
    late = 9.5
    sets = [(20, 0, 0), (2, 15, 3), (0, 8, 12)]
    same(20 * hillt(BEST), 15, 0)
    same(20 * math.exp(-BEST), 2, 0)
    same(20 * hillt(late), 8.6, 1)
    for x, (ink, share), name in zip(xs, ((B, 0.82), (B, 0.15), (COAL, 0.05)), ("bread", "toast", "coal")):
        slice_(c, x, 7.5, 1.35, ink, share)
        words(c, x, 6.45, name)
    for x, (a, b, d), s in zip(xs, sets, (3, 5, 9)):
        rect(c, x - 1.35, 4.15, x + 1.35, 5.9, colour=GREY, width=0.9)
        for i, (px, py) in enumerate(scatter(20, x - 1.3, 4.2, x + 1.3, 5.85, r=0.12, seed=s)):
            if i < a + b:
                mol(c, px, py, "A" if i < a else "B", r=0.12)
            else:
                coal(c, px, py, r=0.12)
    for x in (5.3, 9.1):
        c.arrow((x - 0.3, 7.5), (x + 0.3, 7.5), width=1.4)
        c.arrow((x - 0.3, 5.0), (x + 0.3, 5.0), width=1.4)
    at = plot(c, (2.9, 0.85, 12.4, 3.2), (0, 10), (0, 1), (), (0, 0.5, 1), "", "")
    curve(c, at, hillt, 0, 10, colour=B, width=2.2)
    mark(c, *at(BEST, hillt(BEST)), B)
    words(c, *at(BEST, 0.94), "the top")
    words(c, 7.3, 0.45, "time", colour="mutedtext")
    words(c, 0.1, 7.5, ["what", "you see"], pos="right", gap=0, colour="mutedtext")
    words(c, 0.1, 5.0, ["molecules"], pos="right", gap=0, colour="mutedtext")
    words(c, 0.1, 2.0, ["how much", "of B"], pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.12, "computed")
