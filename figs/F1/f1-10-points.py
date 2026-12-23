"""F1, Chapter 10, fig:wav-points. A tone of 3 Hz with enough readings and with too few."""

import math

import numpy as np

from _f1_10 import FIRST, SECOND, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert all(abs(math.cos(TURN * 3 * n / 4) - math.cos(TURN * n / 4)) < 1e-12 for n in range(9))


@figure("f1-10-points", size=(FULL, 2.3), kind="graph",
        alt="Two graphs of a tone of 3 Hz over 1.5 s. Left: many points follow each crest. Right: seven points on the same pale curve, "
            "and a dashed slow wave of 1 Hz that goes through all of them.")
def points(c):
    x = np.linspace(0, 1.5, 500)
    for x0, rate, words in ((0, 20, "(a) 20 readings in a second"), (7.8, 4, "(b) 4 readings in a second")):
        f = ph.Frame(c, (0, 1.5), (-1.15, 1.15), box=(x0, 0, x0 + 6.0, 3.6))
        f.axes("t", "", "s", "", xticks=(0, 0.5, 1, 1.5), yticks=(-1, 0, 1), xat=-1.15, over=(0.2, 0.15))
        c.curve(f.pts(x, np.cos(TURN * 3 * x)), color=FIRST, width=1.0 if rate == 4 else 0.6)
        if rate == 4:
            c.curve(f.pts(x, np.cos(TURN * x)), color=SECOND, width=1.5, dash="dashed")
        t = np.arange(0, 1.5 + 1e-9, 1 / rate)
        c.points([f(a, b) for a, b in zip(t, np.cos(TURN * 3 * t), strict=True)], color="ink", r=2.2 if rate == 20 else 3.2)
        c.text((x0 + 3.0, 4.15), words, pos="center", gap=0)
    c.view(-0.7, 15.2, -0.6, 4.4)
