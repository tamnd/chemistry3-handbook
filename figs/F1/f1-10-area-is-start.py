"""F1, Chapter 10, fig:wav-area-is-start. Three rates of fading from the same height, and three lines of the same area."""

import math

import numpy as np

from _f1_10 import FIRST, SECOND, SUM
from _f1_10b import real_part

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TIMES = ((0.2, SECOND, "dashed"), (0.4, SUM, "solid"), (0.8, FIRST, "solid"))
NU = np.linspace(-4000, 4000, 8_000_001)
for _tau, _, _ in TIMES:
    assert abs(float(np.sum(_tau * real_part(2 * math.pi * NU * _tau))) * (NU[1] - NU[0]) - 0.5) < 1e-3


@figure("f1-10-area-is-start", size=(FULL, 2.6), kind="graph",
        alt="Left: three falling curves from the same start with the time constants 0.2, 0.4 and 0.8 s. Right: three peaks around zero with the "
            "heights 0.2, 0.4 and 0.8. The lowest is the widest.")
def area_is_start(c):
    f = ph.Frame(c, (0, 2), (0, 1), box=(0, 0, 5.6, 4.0))
    f.axes("t", "", "s", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 1), yticklabels=("0", "s_0"))
    g = ph.Frame(c, (-3, 3), (0, 0.8), box=(7.6, 0, 13.2, 4.0))
    g.axes("", "", "", "", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 0.2, 0.4, 0.8), over=(0.2, 0.25))
    for tau, colour, dash in TIMES:
        c.curve(f.fn(lambda t, k=tau: math.exp(-t / k)), color=colour, width=1.5, dash=dash)
        c.curve(g.fn(lambda v, k=tau: k * float(real_part(2 * math.pi * v * k)), n=500), color=colour, width=1.5, dash=dash)
        y = {0.8: 0.93, 0.4: 0.79, 0.2: 0.65}[tau]
        c.path([f(1.15, y), f(1.45, y)], color=colour, width=1.5, dash=dash)
        c.text(f(1.45, y), f"{tau} s", pos="right", gap=5, color=colour)
        c.text(g(0.12 / tau, 0.8 * tau), f"{tau} s", pos="right", gap=8, color=colour)
    c.label((13.4, 0), r"\nu-\nu_0\ (\mathrm{Hz})", pos="right", gap=3)
    c.text((7.7, 4.45), "real part", pos="right", gap=3)
    c.view(-0.7, 15.6, -0.6, 4.7)
