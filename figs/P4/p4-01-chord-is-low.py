"""P4, Chapter 1, fig:rat-chord-is-low. How much the chord from the start is too low, against the part that has reacted."""

import math

from _p4_01 import FORWARD, HIDDEN, WIDE, frame, page

from chb.figlib import figure

one = lambda x: 100 * (1 + x / 100 / math.log(1 - x / 100)) if x else 0        # noqa: E731  percent, x in percent
two = lambda x: x                                                              # noqa: E731
assert round(one(10)) == 5 and round(one(22)) == 11 and round(100 * 72.9 / 331.3) == 22


@figure("p4-01-chord-is-low", size=(WIDE, 2.5), kind="graph",
        alt="How much too low the chord is, in percent, against the part that has reacted, from 0 to 50 percent. For order two a straight "
            "line up to 50. For order one a lower curve up to 28. At 10 percent of the reaction the two are at 10 and at 5.")
def low(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 50), (0, 50), (1.25, 0.95, 9.3, 5.6))
    f.axes("X", "\\text{too low by}", "\\%", "\\%", xticks=range(0, 51, 10), yticks=range(0, 51, 10), over=0.25)
    f.curve(two, 0, 50, color=HIDDEN)
    f.curve(one, 0, 50, color=FORWARD, dash="dashed")
    c.helper(f(10, 0), f(10, 10))
    for y, colour, pos in ((10, HIDDEN, "above left"), (one(10), FORWARD, "below right")):
        c.point(f(10, y), color=colour, r=2.6)
        c.label(f(10, y), str(round(y)), pos=pos, gap=3, color=colour, tick=True)
    c.text(f(33, 33), "order two", pos="above left", gap=4, color=HIDDEN)
    c.text(f(36, one(36)), "order one", pos="below right", gap=4, color=FORWARD)
