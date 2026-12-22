"""F3, Chapter 7, fig:rep-cost-of-many. How the doubt grows with the number of roundings, for three steps."""

import math

from _f3_07 import GOOD, MEAN, RANGE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def more(k, ratio):
    """The growth of the doubt in percent after k roundings to steps of ratio times u."""
    return 100 * (math.sqrt(1 + k * ratio ** 2 / 12) - 1)


assert (round(more(12, 0.1), 1), round(more(100, 0.1)), round(more(12, 1)), round(more(12, 0.5))) == (0.5, 4, 41, 12)


@figure("f3-07-cost-of-many", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Growth of the doubt in percent against the number of roundings from 0 to 30. For steps as large as u the curve climbs to 87 percent, "
            "for half of u to 27 percent, and for a tenth of u it stays near 1 percent.")
def cost_of_many(c):
    f = ph.Frame(c, (0, 41), (0, 96))
    f.axes("", "", xticks=[10, 20, 30], yticks=[20, 40, 60, 80], over=(0, 0.1))
    c.text(f(0, 106), "growth of the doubt, percent", pos="right", gap=0)
    c.text(f(41, -19), "number of roundings", pos="left", gap=0)
    for ratio, colour, words in ((1, MEAN, "step u"), (0.5, RANGE, "step u/2"), (0.1, GOOD, "step u/10")):
        c.path([f(k / 2, more(k / 2, ratio)) for k in range(61)], color=colour, width=1.6)
        c.text(f(30.6, more(30, ratio) + (2 if ratio == 0.1 else 0)), words, pos="right", gap=0, color=colour)
