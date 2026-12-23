"""S13, Chapter 9, fig:mos-summary-seat-to-charge. What was believed, what was measured, and what follows from it."""

from _s13 import page
from _s13_tags import INKS, box, link

from chb.figlib import FULL, figure


@figure("s13-09-summary-seat-to-charge", size=(FULL, 2.55), kind="map",
        alt="A map of ideas. In the middle row, three boxes with arrows from left to right: X-rays of each metal, measured; the root goes up by equal steps; the proton number is the charge of the nucleus. From the last box two arrows go to: cobalt before nickel, and empty places can be counted. Over the first box stands the old belief, a place by the mass, with a dashed arrow to the last box and the words: three pairs do not fit.")
def way(c):
    page(c, FULL, 2.55)
    y = 3.2
    old = box(c, 2.3, 5.6, 4.0, 1.1, ["believed before:", "the order is the mass"], colour=INKS[3])
    a = box(c, 1.9, y, 3.2, 1.3, ["measured: the", "X-rays of a metal"], colour=INKS[2])
    b = box(c, 6.4, y, 3.4, 1.3, ["the root goes up", "by equal steps"], colour=INKS[1])
    d = box(c, 11.2, y, 3.8, 1.3, ["the number is the", "charge of the nucleus"], colour=INKS[0], strong=True)
    link(c, a, b)
    link(c, b, d)
    link(c, old, (d[0], y + 0.1, d[2], d[3]), dash="dashed")
    c.text((6.1, 5.2), "three pairs do not fit", pos="right", gap=0, color="mutedtext")
    p = box(c, 4.4, 0.75, 5.0, 1.1, ["iodine comes after tellurium,", "nickel after cobalt"])
    q = box(c, 10.6, 0.75, 5.0, 1.1, ["no half proton: the empty", "places can be counted"])
    link(c, d, p)
    link(c, d, q)
