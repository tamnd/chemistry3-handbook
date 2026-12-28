"""T6, Chapter 1, section 2. The concentration on the way into a tank: one step down."""

from _t6 import TANK, TUBE, curve, page, plot, says, words
from _t6_01 import FULL, figure, tank_x, tube_x

import math

H = 2.75


@figure("t6-01-feed-jumps-down", size=(FULL, H), kind="graph",
        alt="The concentration of A against the place on the way, from the feed pipe through the vessel to the outlet. In the tank it falls at once from 1 to one third and stays level. In the tube it falls along a curve from 1 to 0.14.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 9.6, 6.0), (-1, 3), (0, 1.1), (), (0, 0.5, 1), "place on the way", "share of A that is left")
    low, end = 1 - tank_x(2), 1 - tube_x(2)
    assert round(low, 3) == 0.333 and round(end, 3) == 0.135
    for u in (0, 2):
        c.segment(at(u, 0), at(u, 1.1), color="mutedtext", width=0.7, dash="dotted")
    for u, n in ((-0.5, "feed pipe"), (1, "vessel"), (2.5, "outlet")):
        words(c, *(at(u, 0)[0], 1.0), n)
    c.path([at(-1, 1), at(0, 1), at(0, low), at(3, low)], color=TANK, width=2.4)
    curve(c, at, lambda x: math.exp(-x), 0, 2, colour=TUBE, width=2.0)
    c.segment(at(2, end), at(3, end), color=TUBE, width=2.0)
    words(c, 10.0, at(0, low)[1], ["tank: one step", "down to 0.33"], pos="right", colour=TANK)
    words(c, 10.0, at(0, end)[1] - 0.15, ["tube: a slope", "down to 0.14"], pos="right", colour=TUBE)
    says(c, 13.3, 6.5, "computed, both with two chances")
