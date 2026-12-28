"""T3, Chapter 8, fig:dgr-bite-by-bite. The cuts in a straight tail, and the place where a branch stops them."""

from _t3 import WATER, WRONG, cross, page, words
from _t3_08 import head, left, spot, tail

from chb.figlib import FULL, figure


@figure("t3-08-bite-by-bite", size=(FULL, 3.3), kind="mechanism",
        alt="Two tails with the free end on the right. In the upper, straight tail five dashed lines cut off two carbon atoms each, "
            "numbered 1 to 5 from the right. In the lower tail one cut is possible. The next one meets a carbon atom with a branch, "
            "marked in red, and has a cross.")
def views(c):
    page(c, FULL, 3.3)
    def draw(y, n, br, ink):
        p = head(c, 2.4, y)
        pts = tail(c, p[0] + 0.45, y, n, step=0.75, branches=br, rise=0.19, up=0.55, width=1.7, colour=ink)
        c.segment(p, pts[0], width=1.7, color=ink)
        return pts
    pts = draw(6.2, 12, (), "ink")
    for k in range(5):
        a, b = pts[11 - 2 * k - 1], pts[11 - 2 * k - 2]
        x = (a[0] + b[0]) / 2
        c.segment((x, 5.5), (x, 6.95), color=WATER, width=1.4, dash="dashed")
        words(c, x, 7.25, f"{k + 1}", colour=WATER)
    words(c, 11.6, 7.9, "free end", colour=WATER)
    words(c, 2.9, 7.9, "each cut takes two carbon atoms", pos="right")
    words(c, 2.9, 5.05, "the first cut is on the right, at the free end", pos="right", colour="mutedtext")
    pts = draw(2.6, 11, (6,), "ink")
    spot(c, *pts[6], ink=WRONG, r=0.27)
    x = (pts[9][0] + pts[8][0]) / 2
    c.segment((x, 1.9), (x, 3.35), color=WATER, width=1.4, dash="dashed")
    words(c, x, 3.65, "1", colour=WATER)
    x = (pts[7][0] + pts[6][0]) / 2
    c.segment((x, 1.9), (x, 3.35), color=WRONG, width=1.4, dash="dotted")
    cross(c, x, 3.7)
    words(c, pts[6][0] - 0.55, 3.75, "a branch where the tool must work", pos="left", colour=WRONG)
    words(c, 2.9, 1.1, "here the work stops, or takes a slow way round", pos="right", colour="mutedtext")
