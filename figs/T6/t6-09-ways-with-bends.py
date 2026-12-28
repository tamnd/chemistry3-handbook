"""T6, Chapter 9, section 2. A straight pore and one with bends, narrow places and a dead end."""

# names
import math

from _t6 import BACK, mol, page, rect, says, tint, words
from _t6_09 import CLAY, pore, same

from chb.figlib import FULL, figure
# end

H = 2.55


@figure("t6-09-ways-with-bends", size=(FULL, H), kind="particles",
        alt="Two pieces of solid of the same thickness. The left one has a straight pore from the left side to the right side. The right one has a pore with four bends, one narrow place and a dead end. The way through it is twice as long. Molecules stand in both pores.")
def way(c):
    page(c, FULL, H)
    for x0, title, long in ((0.6, "straight", "1"), (7.35, "as in a bead", "about 2")):
        rect(c, x0, 1.95, x0 + 5.4, 5.55, colour=CLAY, width=1.0, fill=tint(CLAY, 0.55), layer=BACK)
        words(c, x0 + 2.7, 5.95, title)
        c.segment((x0, 1.6), (x0 + 5.4, 1.6), width=0.9)
        for x in (x0, x0 + 5.4):
            c.segment((x, 1.5), (x, 1.7), width=0.9)
        words(c, x0 + 2.7, 1.25, f"thickness 1, way through {long}")
    pore(c, [(0.5, 3.75), (6.1, 3.75)], 0.6)
    road = [(7.25, 4.9), (8.6, 4.9), (8.6, 2.6), (9.9, 2.6), (9.9, 4.75), (11.5, 4.75), (11.5, 3.0), (12.85, 3.0)]
    pore(c, [(9.9, 3.7), (10.75, 3.7)], 0.5)
    pore(c, road, 0.6)
    c.path([(10.45, 5.06), (10.7, 4.86), (10.95, 5.06)], closed=True, fill=tint(CLAY, 0.55), color=CLAY, width=1.0)
    c.path([(10.45, 4.44), (10.7, 4.64), (10.95, 4.44)], closed=True, fill=tint(CLAY, 0.55), color=CLAY, width=1.0)
    long = sum(math.dist(p, q) for p, q in zip(road, road[1:])) / 5.6
    same(long, 2.1, 1)
    for i, (x, y) in enumerate(((1.0, 3.85), (1.7, 3.62), (2.5, 3.88), (3.4, 3.65), (4.6, 3.85), (5.5, 3.68))):
        mol(c, x, y, "A")
    for x, y in ((7.6, 4.8), (8.2, 5.0), (8.66, 4.1), (8.5, 3.1), (9.3, 2.65), (9.85, 3.3), (10.4, 3.72), (10.2, 4.75), (11.45, 4.2)):
        mol(c, x, y, "A")
    says(c, 13.35, 0.4, "drawn, not to scale")
