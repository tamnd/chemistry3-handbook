"""F3, Chapter 7, fig:rep-same-number. The standard uncertainty behind 10.0 ± 0.6, for four meanings of the sign."""

import math

from _f3_07 import GOOD, MEAN, RANGE, SPREAD, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = [("standard deviation, 9 readings", 0.6 / math.sqrt(9), SPREAD), ("twice the standard uncertainty", 0.6 / 2, RANGE),
        ("limits of a maker", 0.6 / math.sqrt(3), GOOD), ("standard uncertainty", 0.6, MEAN)]
assert [round(v, 2) for _, v, _ in ROWS] == [0.2, 0.3, 0.35, 0.6]


@figure("f3-07-same-number", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Four bars for the standard uncertainty behind 10.0 plus-minus 0.6. If the 0.6 is a standard deviation of 9 readings it is "
            "0.20, if it is twice the standard uncertainty 0.30, if it is a limit 0.35, and if it is the standard uncertainty 0.60.")
def same_number(c):
    f = ph.Frame(c, (-0.62, 0.7), (0, 4.4))
    for i, (words, v, colour) in enumerate(ROWS):
        y = 3.8 - i
        c.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], fill=tint(colour, 0.45), color=colour, width=0.8)
        c.text(f(-0.02, y), words, pos="left", gap=0, color=colour)
        c.text(f(v + 0.02, y), f"{v:.2f}", pos="right", gap=0, color=colour)
    c.segment(tuple(f(0, 0.2)), tuple(f(0, 4.4)), width=0.7)
    c.text(f(0.7, -0.35), "standard uncertainty u", pos="left", gap=0)
