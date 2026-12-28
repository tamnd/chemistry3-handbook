"""T3, Chapter 8, fig:dgr-two-tails. The straight tail and the branched tail; both ions are C18H29SO3 with one negative charge."""

from _t3 import RIGHT, WRONG, page, words
from _t3_08 import head, left, tail

from chb.figlib import FULL, figure


@figure("t3-08-two-tails", size=(FULL, 3.0), kind="structure",
        alt="Two molecules, each with a sulfonate group and a benzene ring on the left. The upper tail runs straight. The lower "
            "tail has a side branch at every second carbon atom. Both have the formula C18 H29 S O3 with one negative charge.")
def views(c):
    page(c, FULL, 3.0)
    for y, n, br, name, ink in ((5.5, 11, (0,), "straight tail: soft", RIGHT), (2.5, 8, (0, 2, 4, 6), "tail with branches: hard", WRONG)):
        p = head(c, 2.9, y)
        pts = tail(c, p[0] + 0.4, y + 0.1, n, step=0.62, branches=br, rise=0.17, up=0.5, width=1.6, colour=ink)
        c.segment(p, pts[0], width=1.6, color=ink)
        assert n + len(br) == 12
        words(c, 3.2, y + 1.15, name, pos="right", colour=ink)
        words(c, 13.1, y + 1.15, "C$_{18}$H$_{29}$SO$_3^{-}$", pos="left")
    words(c, 0.2, 0.5, "12 carbon atoms in each tail, and 6 in each ring", pos="right", colour="mutedtext")
