"""P7, Chapter 14, fig:abs-inside-outside-skin. The potential through the surface of water."""

import math

from _p7 import WATER, page
from _p7_14 import CLUSTER, EV, SKIN, graph, say, tint

from chb.figlib import BACK, FULL, figure

STEP = (SKIN - CLUSTER) / EV


def potential(x):
    return STEP / (1 + math.exp(x / 0.07))


assert round(potential(-1.5), 2) == 0.17 and potential(1.5) < 1e-6


@figure("p7-14-inside-outside-skin", size=(FULL, 2.6), kind="graph",
        alt="The potential against the way from the water into empty space. In the water it is level at 0.17 volts, and just outside it is level at 0. In between, within half a nanometre, it falls in a smooth step.")
def skin(c):
    page(c, FULL, 2.6)
    f = graph(c, (-1.5, 1.5), (-0.05, 0.25), (1.7, 1.25, 12.7, 5.7), (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), (0, 0.1, 0.2), "way through the surface, nm (width of the skin: a sketch)", "potential, V",
              xl=["−1.5", "−1.0", "−0.5", "0", "0.5", "1.0", "1.5"], grid=False)
    a, b = f(-1.5, -0.05), f(0, 0.25)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)
    f.curve(potential, -1.5, 1.5, width=2.0, color="accent")
    say(c, f(-1.42, 0.225), "in the water", gap=0)
    say(c, f(1.42, 0.225), "empty space", pos="left", gap=0)
    say(c, f(-1.0, 0.135), r"inner potential $\varphi$", gap=0)
    say(c, f(0.55, 0.03), r"outer potential $\psi$", gap=0)
    c.segment(f(-0.35, STEP), f(0.45, STEP), width=0.7, dash="dashed")
    c.arrow(f(0.4, 0), f(0.4, STEP), both=True, width=0.9)
    say(c, f(0.4, 0.1), r"surface step $\chi$", gap=5)
