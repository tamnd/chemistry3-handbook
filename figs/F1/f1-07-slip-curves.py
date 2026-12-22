"""F1, Chapter 7, fig:req-slip-curves. The number of slips in B in games 1 and 2: expected, one simulated game, and the band of many games."""

import random

from _f1_07 import B, FIELD
from _f1_07_slips import band, expected, game, in_b

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

(BAND1, EARLY), (BAND2, _) = band(0.5, 0.5), band(0.5, 0.25)
assert round(100 * EARLY) == 98 and BAND1[1] == (28, 36)
assert [round(b) for b in expected(0.5, 0.25)[1:]] == [32, 40, 38, 32, 26, 21, 16, 12]


@figure("f1-07-slip-curves", size=(FULL, 2.7), kind="graph",
        alt="Two graphs of the number of slips in B against the round, 0 to 8. Each has a band, a line in its middle and nine points. "
            "In game 1 the line has 32 in the rounds 1 and 2 and falls to 2. In game 2 it has its top of 40 in round 2 and is still at 12 in round 8.")
def slip_curves(c):
    for x, title, two, zone in ((0, "game 1", 0.5, BAND1), (11.6, "game 2, slow second step", 0.25, BAND2)):
        f = ph.Frame(c, (0, 8), (0, 50), box=(x, 0, x + 8.0, 5.8))
        f.axes("", "", "", "", xticks=range(9), yticks=(0, 10, 20, 30, 40, 50), over=0.3)
        c.polygon([f(i, lo) for i, (lo, _) in enumerate(zone)] + [f(i, hi) for i, (_, hi) in reversed(list(enumerate(zone)))], fill=tint(FIELD, 0.8), color=None, width=0)
        c.curve([f(i, b) for i, b in enumerate(expected(0.5, two))], color=FIELD, width=1.5)
        c.points([f(i, b) for i, b in enumerate(in_b(game(random.Random(1905), 0.5, two)))], color=B, r=3.2)
        c.text((x + 0.3, 6.35), "slips in B", pos="right", gap=0)
        c.text((x + 7.9, 5.3), title, pos="left", gap=0)
        c.text((x + 4.0, -1.05), "round", pos="center")
    c.view(-0.9, 20.2, -1.4, 6.8)
