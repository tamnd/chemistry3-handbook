"""F2, Chapter 4, fig:wei-drinks-air. The reading of a solid that takes water from the air, in an open boat and in a closed bottle. A sketch."""

import math

from _f2_04 import PUSH, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f2-04-solid-that-drinks-air", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="A graph with no numbers. The reading of a solid in an open boat climbs from the first second on and gets a little less steep. The reading of "
            "the same solid in a closed bottle is a level line from the same start.")
def drinks_air(c):
    f = ph.Frame(c, (0, 10), (0, 1.2))
    f.axes("", "", xticks=[], yticks=[], grid=False, over=(0.4, 0.08))
    c.text(f(0.05, 1.31), "reading", pos="right", gap=4)
    c.text(f(10.4, 0), "time", pos="right", gap=3)
    f.curve(lambda t: 0.3 + 0.95 * (1 - math.exp(-t / 9)), 0, 9.8, color=PUSH, width=1.5)
    c.path([f(0, 0.3), f(9.8, 0.3)], color=WATER, width=1.5)
    c.text(f(5.4, 0.3 + 0.95 * (1 - math.exp(-0.6))), "open boat", pos="above left", color=PUSH, gap=4)
    c.text(f(6.6, 0.3), "closed bottle", pos="below", color=WATER, gap=4)
    f.point(0, 0.3, r=2.4)
