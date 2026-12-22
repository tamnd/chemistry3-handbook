"""F1, Chapter 10, fig:wav-corner-overshoot. The spike at the corner for 4, 10 and 50 sines."""

import math

import numpy as np

from _f1_10 import FIRST, SECOND, SUM
from _f1_10b import square

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

X = np.linspace(0, 0.13, 6000)
TOPS = {n: float(np.max(square(2 * math.pi * X, n))) for n in (4, 10, 50)}
assert {n: round(v, 3) for n, v in TOPS.items()} == {4: 1.184, 10: 1.180, 50: 1.179}


@figure("f1-10-corner-overshoot", size=(WIDE, 2.7), kind="graph",
        alt="The corner of a square wave, enlarged. Three curves rise from zero, go above the roof at 1 and then wave around it. With more sines "
            "the first top is nearer to the corner, but all three tops reach 1.18.")
def corner_overshoot(c):
    f = ph.Frame(c, (0, 0.12), (0, 1.25), box=(0, 0, 10.2, 4.2))
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1), yticks=(0, 0.5, 1), over=(0.2, 0.3))
    c.path([f(0, 0), f(0, 1), f(0.12, 1)], color="muted", width=2.6, opacity=0.5)
    c.path([f(0, 1.179), f(0.12, 1.179)], color="muted", width=0.7, dash="dashed")
    c.text(f(0.12, 1.179), "1.18", pos="right", gap=3)
    x = np.linspace(0, 0.12, 1500)
    for n, colour, width, dash in ((4, FIRST, 1.3, "dashed"), (10, SECOND, 1.3, "solid"), (50, SUM, 1.3, "solid")):
        c.curve(f.pts(x, square(2 * math.pi * x, n)), color=colour, width=width, dash=dash)
    for n, at, colour in ((4, (0.042, 0.72), FIRST), (10, (0.018, 0.5), SECOND), (50, (0.0058, 0.25), SUM)):
        c.text(f(*at), f"{n} sines", pos="right", gap=6, color=colour)
    c.text((5.1, -0.95), "part of one period", pos="center", gap=0)
    c.view(-0.8, 11.2, -1.2, 4.6)
