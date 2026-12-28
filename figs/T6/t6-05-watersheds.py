"""T6, Chapter 5, fig:hys-watersheds. The same map in two colours, for the end of each start, with four roads."""

import math

from _t6 import BACK, MADE, REMOVED, mark, page, plot, ring, says, tint, words
from _t6_05 import COLD, HOT, RIDGE, ridge, road, same, share, tag

from chb.figlib import FULL, figure

SHORE = ridge()
same(SHORE[0][0], 337.0, 1)
same(SHORE[-1][0], 364.7, 1)
STARTS = ((330, 0.0), (360, 0.95), (340, 0.0), (356, 0.78))
ENDS = [road(t, x, 1200) for t, x in STARTS]
assert [abs(r[-1][1] - z) < 1 for r, z in zip(ENDS, (COLD, COLD, HOT, HOT))] == [True] * 4


@figure("t6-05-watersheds", size=(FULL, 3.4), kind="graph",
        alt="The map of temperature and conversion. A line that leans to the right divides it. It begins at 337 kelvins and "
            "conversion 0, runs through the middle state at 343 kelvins and 0.35, and reaches the top near 365 kelvins. Left of it "
            "the land is blue and ends cold, right of it red and ends hot. Four roads start at rings: two run down to 301 kelvins, "
            "two run to 419 kelvins, one of them far around the right side.")
def views(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.6, 1.4, 9.9, 7.3), (290, 450), (0, 1), (300, 320, 340, 360, 380, 400, 420, 440), (0, 0.2, 0.4, 0.6, 0.8, 1), "temperature of the tank, K", "conversion")
    edge = [at(*p) for p in SHORE]
    c.path([at(290, 0), *edge, at(290, 1)], closed=True, color=None, width=0, fill=tint(REMOVED, 0.82), layer=BACK)
    c.path([at(450, 0), *edge, at(450, 1)], closed=True, color=None, width=0, fill=tint(MADE, 0.82), layer=BACK)
    c.path(edge, color="ink", width=1.8)
    for (t, x), rows in zip(STARTS, ENDS):
        ink = REMOVED if rows[-1][1] < 320 else MADE
        pts = [at(a, b) for _, a, b in rows]
        c.path(pts, color=ink, width=1.7)
        far = 0
        for i in range(1, len(pts)):
            far += math.dist(pts[i - 1], pts[i])
            if far > 1.0:
                c.path([pts[i - 1], (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * 1.01, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * 1.01)], arrow="->", color=ink, width=1.7)
                break
        ring(c, *at(t, x), ink, r=0.11)
    for t, ink in ((COLD, REMOVED), (RIDGE, "ink"), (HOT, MADE)):
        mark(c, *at(t, share(t)), ink, r=0.12)
    tag(c, at(312, 0.75), ["ends cold"], colour=REMOVED)
    tag(c, at(400, 0.35), ["ends hot"], colour=MADE)
    words(c, 10.2, 5.9, ["black line:", "the ridge"], pos="right")
    words(c, 10.2, 3.8, ["ring: a start", "square: a", "steady state"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed, an invented tank")
