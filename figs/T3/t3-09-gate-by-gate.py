"""T3, Chapter 9, fig:dlt-gate-by-gate. Three gates in a row, reach and uptake and act; a molecule must pass all three to do harm."""

from _t3 import GREY, WRONG, arrow, cross, page, words
from _t3_09 import SMALL, bead, wall_with_gates
from chb.figlib import FULL, figure


@figure("t3-09-gate-by-gate", size=(FULL, 2.5), kind="drawing",
        alt="Three narrow walls stand in a row, each with one gap, labelled reach, uptake and act, with the word and between them. "
            "A single dot travels left to right and passes through all three gaps to a label harm on the far right. Below, a second "
            "row shows the middle gate closed with a cross, and there the dot stops before it and no harm follows.")
def gatebygate(c):
    page(c, FULL, 2.5)
    xs = [2.2, 5.6, 9.0]
    labels = ["reach", "uptake", "act"]
    # top row: all three open, the molecule passes to harm
    y = 4.5
    for x, t in zip(xs, labels):
        wall_with_gates(c, x, y + 1.2, y - 1.2, [y], width=0.4, gap=0.6)
        words(c, x, y + 1.55, t)
    for a, b in zip([0.8] + xs, xs + [11.6]):
        arrow(c, [(a + 0.3, y), (b - 0.3, y)], colour=SMALL, width=1.0)
    for x in [1.0] + xs:
        bead(c, x, y)
    words(c, 11.5, y, "harm", colour=WRONG, pos="right")
    for mx in [(xs[0] + xs[1]) / 2, (xs[1] + xs[2]) / 2]:
        words(c, mx, y + 0.9, "and", colour=GREY)
    # bottom row: the middle gate is closed, the molecule stops
    y = 1.4
    for x, t in zip(xs, labels):
        closed = x == xs[1]
        wall_with_gates(c, x, y + 0.9, y - 0.9, [] if closed else [y], width=0.4, gap=0.6)
        if closed:
            cross(c, x, y, r=0.18)
    arrow(c, [(1.1, y), (xs[1] - 0.6, y)], colour=SMALL, width=1.0)
    bead(c, 1.0, y)
    bead(c, xs[1] - 0.45, y)
    words(c, 10.0, y, "no harm", pos="left")
