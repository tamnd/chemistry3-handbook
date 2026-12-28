"""T6, Chapter 3, fig:sel-two-plants. Two plants for one mole of B with k2/k1 = 0.1: a stop at the top of the hill, and a stop at half conversion with A sent back."""

import math

from _t6 import A, B, LINE, MAIN, MARK, RIGHT, WRONG, page, panel, rect, says, words
from _t6_03 import BEST, COAL, hillx, same
from _vessels import tube

from chb.figlib import FULL, figure


@figure("t6-03-two-plants", size=(FULL, 3.2), kind="drawing",
        alt="Above, 1.29 mol of A enter a long tube, and a box parts the outlet into 1 mol of B and a waste of 0.10 A and 0.19 C. "
            "Below, 1.04 mol of fresh A meet 1.04 mol that come back and enter a short tube. A box parts the outlet into 1 mol of B "
            "and 0.04 mol of C, and sends A back.")
def views(c):
    page(c, FULL, 3.2)
    x1, x2 = 1 - math.exp(-BEST), 0.5
    y1, y2 = hillx(x1), hillx(x2)
    same(1 / y1, 1.29, 2)
    same((1 - x1) / y1, 0.10, 2)
    same((x1 - y1) / y1, 0.19, 2)
    same(x2 / y2, 1.04, 2)
    same((x2 - y2) / y2, 0.04, 2)
    for y, name, size, ink in ((6.1, ["stop at", "the top"], 3.3, WRONG), (2.6, ["stop", "at half"], 1.45, RIGHT)):
        panel(c, 0.05, y - (1.15 if ink == WRONG else 2.1), 13.4, y + 1.35, None, ink)
        words(c, 0.2, y + 0.85, name, pos="right", gap=0, colour=ink)
        x0 = 3.6 if ink == WRONG else 4.5
        drop = 2.3 if ink == WRONG else 0.693
        tube(c, x0, y, length=size, h=0.6, left=lambda s: math.exp(-(BEST if ink == WRONG else 0.693) * s), arrows=False)
        c.arrow((x0 + size + 0.05, y), (8.1, y), width=1.6)
        rect(c, 8.15, y - 0.6, 9.55, y + 0.6, colour=LINE, width=1.4, fill="#ffffff", layer=MAIN)
        words(c, 8.85, y, ["parts", "them"])
        c.arrow((9.6, y + 0.35), (10.5, y + 0.35), width=1.6)
        words(c, 10.6, y + 0.35, "1.00 B", pos="right", colour=B)
        c.arrow((9.6, y - 0.35), (10.5, y - 0.35), width=1.6)
    c.arrow((1.5, 6.1), (3.5, 6.1), width=1.6)
    words(c, 2.45, 6.5, "1.29 A", colour=A)
    words(c, 10.6, 5.6, ["waste: 0.10 A", "and 0.19 C"], pos="right", colour=COAL)
    c.arrow((0.4, 2.6), (2.75, 2.6), width=1.6)
    words(c, 1.6, 2.25, "1.04 A", colour=A)
    c.circle((3.0, 2.6), 0.2, fill="#ffffff", color="ink", width=1.4, layer=MARK)
    c.arrow((3.25, 2.6), (4.4, 2.6), width=2.4)
    words(c, 3.8, 3.0, "2.08 A", colour=A)
    c.path([(8.85, 1.95), (8.85, 1.0), (3.0, 1.0), (3.0, 2.35)], width=1.6, arrow="->")
    words(c, 5.9, 1.35, "1.04 A goes back", colour=A)
    words(c, 10.6, 2.25, "waste: 0.04 C", pos="right", colour=COAL)
    says(c, 13.2, 0.2, r"computed, $k_2/k_1 = 0.1$, moles for one mole of B")
