"""T3, Chapter 9, fig:dlt-too-large-to-pass. The same molecule before and after a handle is tied on: small enough to slip a gate,
then too wide. The move of the opening colour, drawn. No real group, no harm."""

from _t3 import GREY, page, words
from _t3_09 import CHAIN, SMALL, bead, chain, wall_with_gates
from chb.figlib import figure


@figure("t3-09-too-large-to-pass", size=(5.3, 2.6), kind="drawing",
        alt="Two rows, each a wall with a narrow gate. Top: a single small dot passes through the gate to the far side. Bottom: the "
            "same dot now tied to a long chain; the whole thing is wider than the gate and stays on the near side. A drawing.")
def large(c):
    page(c, 5.3, 2.6)
    for row, y in (("small", 4.9), ("grown", 1.9)):
        spans = wall_with_gates(c, 7.0, y + 1.0, y - 1.0, [y], gap=0.5)
        lo, hi = spans[0]
        if row == "small":
            bead(c, 4.6, y, r=0.16, colour=SMALL)
            bead(c, 9.2, y, r=0.16, colour=SMALL)
            c.segment((5.0, y), (6.6, y), color=GREY, width=1.0)
            c.path([(7.4, y), (8.8, y)], color=GREY, width=1.0, arrow="->")
            words(c, 9.7, y, "it passes", colour="ink", pos="right", size="small")
            _ = (lo, hi)
        else:
            chain(c, 3.7, y, n=5, r=0.13, step=0.3, colour=CHAIN, angle=0.0)
            c.path([(5.4, y), (6.4, y)], color=GREY, width=1.0, arrow="->")
            words(c, 9.7, y, "too wide: it stays", colour="ink", pos="right", size="small")
