"""T1, Chapter 11, Section 1. A loop with a pair of scissors on one arrow, and the same boxes as a row behind the cut."""

from _t1 import arrow, page, words
from _t1_11 import NH3, RED, ROUND, block, ring, scissors

from chb.figlib import FULL, figure

H = 2.35


@figure("t1-11-look-here-first", size=(FULL, H), kind="drawing",
        alt="Left: four boxes 1 to 4 in a ring. A pair of scissors stands at the arrow from box 4 back to box 1. Right: the same four boxes in a row from left to right. The arrow into box 1 begins with the word guess, and the arrow out of box 4 ends with the word result. A dashed line under the row says: compare.")
def way(c):
    page(c, FULL, H)
    x, y = 2.5, 3.0
    ring(c, x, y, "1234", rx=1.35, ry=1.15, w=0.95, h=0.75)
    scissors(c, x - 1.35, y, 0)
    words(c, x + 0.1, 0.85, "a loop has no left end")
    words(c, x + 0.1, 5.3, "cut here", colour=RED)
    c.path([(x - 0.75, 5.15), (x - 1.75, 4.95), (x - 1.95, 3.6), (x - 1.55, 3.15)], color=RED, width=0.9, arrow="->", smooth=True)
    xs = (7.2, 8.8, 10.4, 12.0)
    for k, v in enumerate(xs):
        block(c, v, 3.6, str(k + 1), 0.95, 0.75)
        if k:
            arrow(c, [(xs[k - 1] + 0.475, 3.6), (v - 0.475, 3.6)])
    arrow(c, [(5.95, 3.6), (6.725, 3.6)], colour=ROUND)
    arrow(c, [(12.475, 3.6), (13.25, 3.6)], colour=ROUND)
    words(c, 6.15, 4.1, "guess", colour=ROUND)
    words(c, 12.85, 4.4, "result", colour=ROUND)
    c.path([(12.95, 3.4), (12.95, 2.3), (6.2, 2.3), (6.2, 3.4)], color=RED, width=1.1, dash="dashed", arrow="<->")
    words(c, 9.6, 1.9, "are they the same?", colour=RED)
    words(c, 9.6, 0.85, "behind the cut it is a row", colour=NH3)
