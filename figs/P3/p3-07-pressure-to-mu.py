"""P3, Chapter 7, fig:pot-pressure-to-mu. The chemical potential of a gas against its pressure and against the logarithm."""

import math

from _p3 import page
from _p3_07 import GIBBS, MATTER, RT, log_mu, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
STEP = log_mu(10)
assert round(STEP, 2) == 5.71
DOTS = (0.01, 0.1, 1, 10)


@figure("p3-07-pressure-to-mu", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of the same numbers. On the left the chemical potential against the pressure from 0 to 12 bar: a curve "
            "that falls without end near zero and flattens later. On the right against the logarithm of the pressure: a "
            "straight line, with dots at 0.01, 0.1, 1 and 10 bar, each 5.71 kJ/mol over the one before.")
def both(c):
    page(c, FULL, 3.0)
    y = {"y": r"\mu-\mu^\circ", "yunit": "kJ/mol", "yticks": [-10, -5, 0, 5]}
    f = ph.Frame(c, (0, 12), (-13, 7), box=(0.95, 0.9, 5.5, 6.5))
    f.axes("p", "", "bar", "", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=y["yticks"], over=0.2)
    f.curve(log_mu, math.exp(-13 / RT), 12, color=GIBBS, width=1.6, n=1500)
    g = ph.Frame(c, (-2.3, 1.3), (-13, 7), box=(7.8, 0.9, 12.3, 6.5))
    g.axes(r"\log(p/p^\circ)", "", "", "", xticks=[-2, -1, 0, 1], yticks=y["yticks"], over=0.2)
    g.curve(lambda s: STEP * s, -2.27, 1.2, color=GIBBS, width=1.6)
    for p in DOTS:
        f.point(p, log_mu(p), r=2.0)
        g.point(math.log10(p), log_mu(p), r=2.0)
    for s in (-2, -1, 0):
        c.path([g(s, STEP * s), g(s + 1, STEP * s), g(s + 1, STEP * (s + 1))], color=MATTER, width=0.9)
    c.text(g(0, STEP * -0.5), "5.71", pos="right", color=MATTER, gap=3)
    for q in (f, g):
        c.text(q(q.xr[0], 7) + (0.1, 0.35), r"$\mu-\mu^\circ$ (kJ/mol)", pos="right", gap=4)
    words(c, f(7, -9), "the same numbers", color="mutedtext")
