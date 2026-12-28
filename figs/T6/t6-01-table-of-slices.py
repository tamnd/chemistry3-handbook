"""T6, Chapter 1, section 3. Ten steps on the smooth curve of the tube."""

import math

from _t6 import REAL, TANK, TUBE, curve, mark, page, plot, says, words
from _t6_01 import FULL, LOWER, STAIRS, figure, same

H = 3.2


@figure("t6-01-table-of-slices", size=(FULL, H), kind="graph",
        alt="The share of A against k tau from 0 to 2. A smooth curve falls to 0.135. Ten steps with the rate of the start of each slice end lower, at 0.107. Ten steps with the rate of the end of each slice end higher, at 0.162. The smooth curve runs between them.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 9.8, 7.0), (0, 2), (0, 1), (0, 0.4, 0.8, 1.2, 1.6, 2.0), (0, 0.2, 0.4, 0.6, 0.8, 1.0), r"$k\tau$", "share of A that is left", grid=True)
    curve(c, at, lambda x: math.exp(-x), 0, 2, colour=TUBE, width=2.4)
    for values, colour in ((STAIRS, REAL), (LOWER, TANK)):
        c.path([at(0.2 * n, v) for n, v in enumerate(values)], color=colour, width=1.0)
        for n, v in enumerate(values):
            mark(c, *at(0.2 * n, v), colour, r=0.07)
    for v, y, colour, name in ((LOWER[10], 0.30, TANK, "rate of the end"), (math.exp(-2), 0.17, TUBE, "smooth curve"), (STAIRS[10], 0.04, REAL, "rate of the start")):
        words(c, 10.1, at(0, y)[1], f"{v:.3f}  {name}", pos="right", colour=colour)
        c.segment(at(2.01, v), (10.05, at(0, y)[1]), color=colour, width=0.7)
    same(LOWER[10], 0.162, 3)
    same(STAIRS[10], 0.107, 3)
    same(math.exp(-2), 0.135, 3)
    says(c, 13.3, 7.6, "computed in ten slices")
