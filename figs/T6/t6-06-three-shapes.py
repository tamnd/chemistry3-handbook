"""T6, Chapter 6, fig:rwy-three-shapes. A slab, a long cylinder and a sphere with the same half-width and their limits."""

import math

from _t6 import GREY, MADE, mark, page, rect, says, tint, words
from _t6_06 import wavy

from chb.figlib import FULL, figure


@figure("t6-06-three-shapes", size=(FULL, 3.0), kind="drawing",
        alt="Three grey bodies with the same half-width b, marked by an arrow from the middle to the nearest side. A wide flat slab "
            "has the limit 0.88, a long cylinder 2.00 and a sphere 3.32. Blue wavy arrows show where heat leaves: the slab above "
            "and below, the cylinder all around its side, the sphere in all directions.")
def views(c):
    page(c, FULL, 3.0)
    G = tint(GREY, 0.72)
    rect(c, 0.5, 3.0, 4.3, 5.0, colour=GREY, width=1.6, fill=G)
    for x in (1.2, 3.6):
        wavy(c, (x, 5.1), (x, 5.8), width=1.6)
        wavy(c, (x, 2.9), (x, 2.2), width=1.6)
    c.path([(6.2, 5.6), (6.2, 2.6)], color=GREY, width=1.6)
    c.path([(8.2, 5.6), (8.2, 2.6)], color=GREY, width=1.6)
    e = lambda y, a0, a1, r=1.0: [(7.2 + r * math.cos(math.pi * a / 30), y + 0.3 * math.sin(math.pi * a / 30)) for a in range(a0, a1 + 1)]
    c.path([*e(5.6, 0, 30), *e(2.6, 30, 60)], closed=True, color=None, width=0, fill=G)
    c.path(e(5.6, 0, 60), closed=True, color=GREY, width=1.6, fill=tint(GREY, 0.85))
    c.path(e(2.6, 30, 60), color=GREY, width=1.6)
    for y in (3.2, 4.9):
        wavy(c, (6.1, y), (5.4, y), width=1.6)
        wavy(c, (8.3, y), (9.0, y), width=1.6)
    c.circle((11.5, 4.0), 1.0, color=GREY, width=1.6, fill=G)
    for k in range(6):
        a = math.pi * (k / 3 + 1 / 6)
        wavy(c, (11.5 + 1.1 * math.cos(a), 4.0 + 1.1 * math.sin(a)), (11.5 + 1.8 * math.cos(a), 4.0 + 1.8 * math.sin(a)), width=1.6)
    for p, q in (((2.4, 4.0), (2.4, 5.0)), ((7.2, 4.0), (8.2, 4.0)), ((11.5, 4.0), (12.5, 4.0))):
        c.path([p, q], arrow="->", color="ink", width=1.3)
        mark(c, *p, r=0.05)
    words(c, 2.65, 4.45, "$b$")
    words(c, 7.65, 4.25, "$b$")
    words(c, 11.95, 4.25, "$b$")
    for x, n, v in ((2.4, "flat heap", "0.88"), (7.2, "long round heap", "2.00"), (11.5, "ball", "3.32")):
        words(c, x, 6.75, n)
        words(c, x, 1.35, "limit " + v, colour=MADE)
    says(c, 13.2, 0.35, "computed, each number belongs to a shape and to no substance")
