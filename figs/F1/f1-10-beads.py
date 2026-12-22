"""F1, Chapter 10, fig:wav-beads. The first 0.8 s of the computed hum of ethanol."""

import numpy as np

from _f1_10 import J, STEP, SUM, hum, ribbon, span

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-10-beads", size=(FULL, 2.5), kind="graph",
        alt="The hum as a band against the time, from 0 to 0.8 s. It looks like beads on a string: thick at 0, 0.14, 0.28 and 0.42 s, "
            "and thin as a line at 0.07, 0.21 and 0.35 s. Each bead is lower than the one before.")
def beads(c):
    f = ph.Frame(c, (0, 0.8), (-5, 5), box=(0, 0, 13.4, 4.8))
    f.axes("t", "s", "s", "", xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(-5, 0, 5))
    t = np.arange(0, 0.8, STEP / 4)
    c.curve(f.pts(*ribbon(t, hum(t).real, 500)), color=SUM, width=0.45)
    a, b = 0.5 / J, 1.5 / J
    for x in (a, b):
        c.segment(f(x, 0.6), f(x, 4.5), color="muted", width=0.6)
    span(c, f(a, 4.3), f(b, 4.3), "0.141 s")
    c.view(-0.8, 14.5, -0.6, 5.4)
