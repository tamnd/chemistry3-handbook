"""P2, Chapter 1, fig:eqp-same-end. One mixture, three speeds: the readings of the model with three time constants."""

import math

from _p2_01 import CO2, GRAMS, KEPT, MARK, SODA, START

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SPEEDS = ((10.0, SODA, "solid"), (25.0, MARK, "dashed"), (100.0, CO2, "dashdotted"))      # s, choices and no measurement
LEVEL = START - GRAMS["CO2"] + KEPT
assert round(LEVEL, 1) == 294.9
ALT = ("A graph of the reading of the scale against time, from 0 to 300 seconds, with three curves. All start at "
       "300 g and all end at the same level, 294.9 g. One gets there in one minute, one in two, and one is not quite there after five.")


def curve(tau):
    return lambda t: LEVEL + (START - LEVEL) * math.exp(-t / tau)


@figure("p2-01-same-end", size=(FULL, 2.5), aspect="auto", alt=ALT, kind="graph")
def same_end(c):
    f = ph.Frame(c, (0, 330), (294, 301))
    f.axes("t", "m", "s", "g", xticks=range(0, 301, 60), yticks=range(294, 302), over=(8, 0.35))
    c.segment((0, LEVEL), (330, LEVEL), color="muted", width=0.7)
    for tau, colour, dash in SPEEDS:
        f.curve(curve(tau), 0, 330, color=colour, dash=dash, n=400)
    for (_, colour, _), at, words in zip(SPEEDS, ((3, 295.4), (44, 296.12), (106, 297.2)), ("fast", "as in the opening", "slow")):
        c.text(at, words, pos="right", color=colour, gap=0, halo=True)
    c.text((230, 294.45), "the equation fixes this level", pos="center")
