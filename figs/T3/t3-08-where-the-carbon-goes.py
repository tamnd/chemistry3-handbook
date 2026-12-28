"""T3, Chapter 8, fig:dgr-where-the-carbon-goes. 100 carbon atoms of an easy substance after four weeks."""

from _t3 import GONE, WRONG, arrow, page, says, wall, words
from _t3_08 import MUD

from chb.figlib import FULL, figure


@figure("t3-08-where-the-carbon-goes", size=(FULL, 2.9), kind="drawing",
        alt="One hundred dots in a square on the left stand for the carbon of the substance. Arrows lead to three groups on the "
            "right: 60 dots of carbon dioxide, 30 dots in new cells and 10 dots in pieces and rest.")
def views(c):
    page(c, FULL, 2.9)
    wall(c, 0.7, 5.6, [(100, "dot", "ink")], cols=10, step=0.3, r=0.1)
    words(c, 2.05, 6.3, "day 0")
    words(c, 2.05, 2.25, ["100 carbon atoms", "of the substance"])
    for y, n, ink, t in ((5.6, 60, GONE, "60 in the gas CO$_2$: seen by the meter"), (3.45, 30, MUD, "30 in new cells"), (1.8, 10, WRONG, "10 in pieces, not yet done")):
        wall(c, 6.2, y, [(n, "dot", ink)], cols=20, step=0.3, r=0.1)
        words(c, 6.05, y + 0.45, t, pos="right", colour=ink)
        arrow(c, [(3.8, 4.2), (5.8, y - (0.3 if n == 60 else 0.15))], colour=ink, width=1.6)
    words(c, 9.0, 6.75, "day 28")
    says(c, 13.1, 0.4, "our round numbers")
