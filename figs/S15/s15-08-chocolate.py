"""S15, Chapter 8, fig:yld-chocolate. Melted chocolate goes into a mould, and some of it stays behind."""

import math

from _s15 import MARK, open_cup, page, pocket_scale, spoon
from _s15_06 import way
from _s15_08 import COCOA, hand

from chb.figlib import FULL, figure, tint


@figure("s15-08-chocolate", size=(FULL, 2.0), kind="drawing",
        alt="From left to right: a bowl with chocolate on its wall, 100 g melted. A spoon with chocolate on it. A hand with chocolate on the tips of the fingers. A mould with chocolate on a pocket scale that shows 87 g.")
def f(c):
    page(c, FULL, 2.0)
    open_cup(c, 2.1, 0.75, 3.4, 1.7, 0.16, COCOA)
    for x, y, r in ((0.95, 1.75, 0.17), (1.35, 1.35, 0.13), (3.1, 1.85, 0.19), (2.7, 1.3, 0.12), (2.1, 1.35, 0.1)):
        c.circle((x, y), r, n=20, width=0.4, color=COCOA, fill=tint(COCOA, 0.3))
    c.text((2.1, 0.35), "bowl: 100 g melted")
    spoon(c, 4.9, 1.5, 2.2, colour=COCOA)
    c.text((5.4, 0.35), "spoon")
    hand(c, 8.0, 2.1)
    c.text((8.0, 0.35), "fingers")
    y = pocket_scale(c, 11.5, 0.75, "87 g", 3.0)
    c.path([(10.2, y + 0.75), (10.35, y + 0.03), (12.65, y + 0.03), (12.8, y + 0.75)], closed=True, width=1.1, fill=tint("ink", 0.85))
    for k in range(4):
        u = 10.72 + 0.52 * k
        c.rounded_rect(u - 0.2, y + 0.2, u + 0.2, y + 0.75, 0.05, width=0.6, fill=tint(COCOA, 0.25))
    c.text((11.5, 0.35), "mould on a scale")
    way(c, [(2.6, 2.95), (4.8, 4.2), (8.3, 4.35), (11.3, 2.65)], colour=MARK)
    c.text((6.4, 4.7), "poured", color=MARK)
