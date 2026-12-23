"""E1, Chapter 7, fig:bak-cola-loses-mass. The gas in an open half-litre bottle: 3 g at the start and 40 percent of it after a day at 23 °C."""

import math

from _e1_07 import page, ph

from chb.figlib import WIDE, figure

H = 2.9
START, LEFT = 3.0, 0.40                                              # g (kuntzleman2021), and the share after 24 h (taylor2014)
HOURS = [i / 4 for i in range(193)]


def warm(h):
    return START * LEFT ** (h / 24)


assert round(warm(24), 1) == 1.2 and round(warm(48), 2) == 0.48 and round(24 * math.log(0.5) / math.log(LEFT)) == 18


@figure("e1-07-cola-loses-mass", size=(WIDE, H), kind="graph",
        alt="A graph of the mass of the gas against the time in hours. The line for 23 degrees falls from 3 g to 1.2 g after 24 hours and to 0.5 g after 48 hours. A dashed "
            "line for the fridge falls more slowly, and it has no numbers.")
def cola_loses_mass(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 48), (0, 3), box=(0.9, 1.0, 8.9, 6.2))
    f.axes("", "", xticks=(0, 12, 24, 36, 48), yticks=(0, 1, 2, 3), over=(0.2, 0.25))
    c.text((0.9, 6.85), "gas in the drink (g)", pos="right", gap=2)
    c.text((8.9, 0.35), "time (h)", pos="left", gap=0)
    c.path([tuple(p) for p in f.pts(HOURS, [warm(h) for h in HOURS])], color="#BE123C", width=1.7)
    c.path([tuple(p) for p in f.pts(HOURS, [START * LEFT ** (h / 60) for h in HOURS])], color="#1D4ED8", width=1.2, dash="dashed")
    c.point(f(24, warm(24)), color="#BE123C", r=2.2)
    c.text(f(24, warm(24)), "measured: 40 \\% left", pos="above right", gap=3, color="#BE123C")
    c.text(f(48, warm(48)), "23 °C", pos="right", gap=4, color="#BE123C")
    c.text(f(48, START * LEFT ** (48 / 60)), "fridge", pos="right", gap=4, color="#1D4ED8")
