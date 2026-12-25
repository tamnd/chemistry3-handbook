"""P7, Chapter 11, fig:imp-opening-spectrum. A measured spectrum, without a name beside it."""

from _p7 import page
from _p7_11 import CELL, dots, plane

from chb.figlib import FULL, figure

SHOWN = [p for p in CELL if p[2] > -1.2]
assert len(SHOWN) == 39 and SHOWN == CELL[5:]


@figure("p7-11-opening-spectrum", size=(FULL, 2.55), kind="graph",
        alt="A graph with the same scale on both axes, in thousandths of an ohm. Thirty-nine dots begin a little below the level axis at 13.7, rise to a flat arc with its top at 16.0 and 1.4, "
            "sink to 0.3 at 18.2 and climb again in a straight line to 19.8 and 2.0.")
def opening(c):
    page(c, FULL, 2.55)
    f = plane(c, 1.6, 1.15, 1.5, (13, 20.3), (-1.4, 2.0), range(13, 21), (-1, 0, 1, 2), of="thousandths of an ohm", yl=["−1", "0", "1", "2"])
    c.segment(f(13, 0), f(20.3, 0), width=0.7)
    dots(c, f, SHOWN, r=0.075)
