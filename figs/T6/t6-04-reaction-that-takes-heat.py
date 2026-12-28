"""T6, Chapter 4, section 6. A reaction that takes heat: the line leans to the left, and the bed runs cold."""

# names
import math

from _t6 import A, GREY, LINE, MADE, REMOVED, mark, mol, page, root, says, words
from _t6_04 import R, chart, same

from chb.figlib import FULL, figure
# end

H = 3.45
HEAT, COMPANIONS, FEED = 120e3, 200.0, 620.0                         # J/mol taken, J/K for each mole of A, °C


def share(celsius):
    """The equilibrium of the invented A to B and C, which has K = 1 at 550 °C, with four parts of steam."""
    k = math.exp(-HEAT / R * (1 / (celsius + 273.15) - 1 / 823.15))
    return root(lambda x: x * x - k * (1 - x) * (5 + x), 0, 1)


@figure("t6-04-reaction-that-takes-heat", size=(FULL, H), kind="graph",
        alt="The map of temperature and conversion for an invented reaction that takes heat. The curve of equilibrium climbs to the right. From 620 degrees the line of the first bed climbs to the left and ends at 416 degrees and 0.34. A red arrow heats the gas back to 620, and the second bed ends at 470 degrees and 0.59. After a third bed it is 0.77.")
def way(c):
    page(c, FULL, H)
    fall = HEAT / COMPANIONS
    same(fall, 600, 0)
    at = chart(c, (1.7, 1.4, 9.6, 7.5), ts=(350, 650), tt=(350, 400, 450, 500, 550, 600, 650))
    c.path([at(350 + 5 * i, share(350 + 5 * i)) for i in range(61)], color=LINE, width=2.2)
    x = 0.0
    for t, y in ((416, 0.34), (470, 0.59), (513, 0.77)):
        u = root(lambda v: x - (v - FEED) / fall - share(v), 200, FEED)
        same(u, t, 0)
        same(share(u), y, 2)
        c.arrow(at(FEED, x), at(u, share(u)), color=REMOVED, width=2.4)
        mark(c, *at(FEED, x), "ink")
        x = share(u)
        mark(c, *at(u, x), "ink")
        if y < 0.7:
            c.arrow(at(u + 4, x), at(FEED - 4, x), color=MADE, width=2.0)
    words(c, *at(500, 0.10), "first bed", pos="left", colour=REMOVED)
    words(c, *at(545, 0.29), "a fire heats again", colour=MADE)
    words(c, *at(356, 0.93), "equilibrium climbs to the right", pos="right")
    c.segment(at(500, 0.90), at(556, share(556) - 0.0), color=GREY, width=0.8)
    words(c, 10.0, 6.0, ["The gas cools itself.", "It gets slower, and", "its limit comes down."], pos="right", colour=REMOVED)
    says(c, 13.35, 0.4, "computed, invented reaction")
