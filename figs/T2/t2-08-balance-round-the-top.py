"""T2, Chapter 8, fig:eqs-balance-round-the-top. The box round the top of a column: one stream in, two streams out."""

from _t2 import STILL, WATER
from _t2_08 import HEAVY, page, rect, words

from chb.figlib import FULL, figure


@figure("t2-08-balance-round-the-top", size=(FULL, 3.1), kind="apparatus",
        alt="The upper part of a column with five floors and a condenser. A dashed box goes round the top and cuts the column between "
            "floor three and floor four. Vapour with y goes into the box, liquid with x and the product with x D come out.")
def views(c):
    page(c, FULL, 3.1)
    c.path([(3.0, 0.5), (3.0, 6.2), (6.0, 6.2), (6.0, 0.5)], color="ink", width=1.4)
    for i in range(5):
        y = 5.2 - 0.95 * i - (0.5 if i > 2 else 0)
        rect(c, 3.0, y, 6.0, y + 0.3, colour=None, fill=HEAVY, k=0.6)
        for j in range(13):
            c.segment((3.05 + 0.235 * j, y), (3.18 + 0.235 * j, y), color="ink", width=1.7)
        words(c, 2.45, y + 0.12, str(i + 1))
    c.path([(4.5, 6.2), (4.5, 6.9), (7.6, 6.9)], color=WATER, width=1.6, arrow="->")
    rect(c, 7.6, 6.4, 9.6, 7.3, colour="ink", fill=WATER, k=0.85, width=1.2)
    words(c, 8.6, 6.85, "condenser")
    c.path([(8.6, 6.4), (8.6, 5.85), (6.05, 5.85)], color=STILL, width=1.6, arrow="->")
    c.arrow((8.6, 5.1), (11.2, 5.1), color=STILL, width=1.6)
    c.segment((8.6, 5.85), (8.6, 5.1), color=STILL, width=1.6)
    c.path([(1.8, 2.95), (10.3, 2.95), (10.3, 7.55), (1.8, 7.55)], closed=True, color="ink", width=1.3, dash="dashed")
    c.arrow((3.9, 2.35), (3.9, 3.15), color=WATER, width=2.0)
    c.arrow((5.1, 3.2), (5.1, 2.35), color=STILL, width=2.0)
    words(c, 2.75, 2.55, "in: vapour, $y$", pos="left", colour=WATER)
    words(c, 6.25, 2.55, "out: liquid, $x$", pos="right", colour=STILL)
    words(c, 10.5, 5.65, "out: product,", pos="right", colour=STILL)
    words(c, 11.3, 5.1, r"$x_\mathrm{D}$", pos="right", colour=STILL)
