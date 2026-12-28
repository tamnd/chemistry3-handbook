"""T3, Chapter 9, fig:dlt-opening. A wall with narrow gates: small beads pass to the inside of a body, a chain of beads stays out."""

from _t3 import WATER, page, tint, words
from _t3_09 import CHAIN, SMALL, bead, chain, wall_with_gates
from chb.figlib import BACK, FULL, figure


@figure("t3-09-opening-beads-at-a-gate", size=(FULL, 3.45), kind="drawing",
        alt="A tall wall runs up the middle of the picture with three narrow gaps in it. On the left are single small dots and one "
            "short string of five dots joined in a line. Small single dots lie on both sides of the wall, having slipped through "
            "the gaps. The string of joined dots is wider than any gap and stays on the left. The right side is shaded as the "
            "inside of a body.")
def opening(c):
    page(c, FULL, 3.45)
    xw, y0, y1 = 6.9, 0.7, 8.1
    c.polygon([(xw, y0), (13.3, y0), (13.3, y1), (xw, y1)], fill=tint(WATER, 0.9), color=None, layer=BACK)
    words(c, 3.4, 7.7, "the drink")
    words(c, 10.1, 7.7, "the inside of a body")
    gaps = [2.2, 4.3, 6.4]
    wall_with_gates(c, xw, y1, y0, gaps, width=0.55, gap=0.34)
    # small beads: some still outside, some already through, two right in a gate
    for x, y in [(2.0, 2.4), (3.1, 3.4), (1.7, 5.0), (3.4, 6.1), (2.5, 6.9), (4.9, 1.9), (4.6, 5.6)]:
        bead(c, x, y)
    bead(c, xw, 2.2)                                                 # one passing through the lowest gate
    bead(c, xw, 6.4)
    for x, y in [(7.9, 2.2), (9.2, 3.4), (8.3, 5.2), (10.4, 6.3), (11.6, 2.6), (10.0, 1.6), (12.0, 5.0), (9.0, 6.8)]:
        bead(c, x, y)
    # the chain: too wide for a gate, waits on the left in front of the middle gate
    chain(c, 5.3, 3.6, n=5, step=0.5, colour=CHAIN, angle=1.35)
    words(c, 2.9, 1.1, "a single molecule passes", colour=SMALL, pos="center")
    words(c, 2.6, 4.2, "a chain is too wide", colour=CHAIN, pos="center")
