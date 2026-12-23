"""F1, Chapter 10, fig:wav-ethanol-short. The two groups of ethanol from 1 s and from 0.1 s of the hum."""

import numpy as np

from _f1_10 import CARRIER, CH2, CH3, FIRST, MHZ, SECOND
from _f1_10c import cut_line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def crests(centre, length):
    y = cut_line(np.linspace(centre - 14, centre + 14, 5601), length).real
    return int(np.sum((y[1:-1] > y[:-2]) & (y[1:-1] > y[2:]) & (y[1:-1] > 0.2 * y.max())))


assert (crests(CH2, 1), crests(CH3, 1), crests(CH2, 0.1), crests(CH3, 0.1)) == (4, 3, 1, 1)


@figure("f1-10-ethanol-short", size=(FULL, 2.6), kind="spectrum",
        alt="Two enlarged pieces of the spectrum around 3.645 and 1.175 ppm. The solid curve has four sharp lines on the left and three on the right. The "
            "dashed curve has one low broad hump at each place.")
def ethanol_short(c):
    for x0, centre, colour, middle in ((0, CH2, SECOND, 3.645), (7.7, CH3, FIRST, 1.175)):
        f = ph.Frame(c, (-28, 28), (-0.08, 0.75), box=(x0, 0, x0 + 6.5, 4.0))
        nu = np.linspace(-28, 28, 2200)
        c.path([f(-28, 0), f(28.5, 0)], width=0.8)
        c.curve(f.pts(-nu, cut_line(nu + centre, 1).real), color=colour, width=1.1)
        c.curve(f.pts(-nu, cut_line(nu + centre, 0.1).real), color="ink", width=1.5, dash="dashed")
        for d in (-0.05, 0, 0.05):
            x = -((middle + d) * MHZ - CARRIER - centre)
            c.tick(f(x, 0), (0, 1))
            c.text(f(x, -0.08), f"{middle + d:.3f}", pos="below", gap=3, tick=True)
        c.text((x0 + 3.25, -1.0), "ppm", pos="center", gap=0)
    c.text((7.9, 3.4), "1 s", pos="right", gap=0, color=FIRST)
    c.text((7.9, 1.3), "0.1 s", pos="right", gap=0)
    c.text((0.2, 2.4), "1 s", pos="right", gap=0, color=SECOND)
    c.text((0.2, 1.3), "0.1 s", pos="right", gap=0)
    c.view(-0.4, 14.6, -1.3, 4.2)
