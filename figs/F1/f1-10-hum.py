"""F1, Chapter 10, fig:wav-hum. The computed signal of ethanol, whole and its first 20 ms."""

import numpy as np

from _f1_10 import FIRST, READINGS, STEP, hum, ribbon

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-10-hum", size=(FULL, 3.2), kind="graph",
        alt="Two graphs of the signal against the time. The upper one looks like a string of dark beads. The first is 5 high, each "
            "one is lower than the one before, and nothing is left after three seconds. The lower one shows the first 20 ms: a fast wave with 28 "
            "crests rides on a slower wave with 8.")
def hum_figure(c):
    f = ph.Frame(c, (0, 3.408), (-5, 5), box=(0, 4.4, 13.6, 7.4))
    f.axes("t", "s", "s", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(-5, 0, 5))
    t = np.arange(READINGS) * STEP
    c.curve(f.pts(*ribbon(t, hum(t).real, 700)), color=FIRST, width=0.35)
    c.text((13.2, 6.9), "(a) the whole record", pos="left", gap=0)
    g = ph.Frame(c, (0, 20), (-5, 5), box=(0, 0, 13.6, 3.0))
    g.axes("t", "s", "ms", "", xticks=range(0, 21, 5), yticks=(-5, 0, 5))
    x = np.linspace(0, 20, 1400)
    c.curve(g.pts(x, hum(x / 1000).real), color=FIRST, width=0.8)
    c.text((13.2, 3.25), "(b) its first 20 ms", pos="left", gap=0)
    c.view(-0.8, 15.0, -0.6, 7.9)
