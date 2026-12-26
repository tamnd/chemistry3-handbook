"""B1, Chapter 10, fig:swe-four. Maltose, cellobiose, lactose and sucrose as flat rings with the link in colour."""

from _b1 import page
from _b1_10 import ALPHA, BETA, OTHER, heading, pair, say
from chb.figlib import FULL, figure

H = 3.35


@figure("b1-10-four-doubles", size=(FULL, H), kind="structure",
        alt="Four double sugars as pairs of flat rings. Maltose: two glucose rings with the link down, alpha-1,4, in brown. Cellobiose: two glucose rings with the link up, beta-1,4, in blue, and the second ring turned over. Lactose: as cellobiose, but the OH group at carbon 4 of the first ring is up, in red violet. Sucrose: a glucose ring and a ring of five, joined by carbon 1 and carbon 2.")
def f(c):
    page(c, FULL, H)
    left = {"cellobiose": {}, "lactose": {"colours": {4: OTHER}}}
    for x, y, kind, name, colour in ((1.95, 6.0, "maltose", r"$\alpha$-1,4", ALPHA), (8.7, 6.0, "cellobiose", r"$\beta$-1,4", BETA),
                                     (1.95, 1.9, "lactose", r"$\beta$-1,4", BETA), (8.7, 1.9, "sucrose", r"$\alpha$-1,$\beta$-2", ALPHA)):
        pair(c, x, y, kind, size=0.92, gap=1.0, ink=colour, left=left.get(kind))
        heading(c, x + 0.75, y + 1.95, kind)
        say(c, x + 2.3, y + 1.95, name, colour)
