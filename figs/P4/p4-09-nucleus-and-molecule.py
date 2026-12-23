"""P4, Chapter 9, fig:alo-nucleus-and-molecule. The constant of a nucleus stays, and the constant of N2O5 grows by a factor of 144."""

import numpy as np
from _p4_09 import CURVE, FULL, GREY, N2O5, R, SMALL, frame, math, page, text

from chb.figlib import figure

H = 2.6
K = dict(zip(np.round(N2O5.t), N2O5.k, strict=True))
UP = {t: k / K[25] for t, k in K.items() if t >= 25}
assert round(UP[65]) == 144


def line(t):
    """The fitted line, as a factor against its own value at 25 °C."""
    return math.exp(N2O5.e * 1e3 / R * (1 / 298.15 - 1 / (t + 273.15)))


@figure("p4-09-nucleus-and-molecule", size=(FULL, H), kind="graph",
        alt="How many times faster than at 25 degrees Celsius, on an axis of powers of ten, from 25 to 65 degrees. For a nucleus a level line at one. For dinitrogen pentoxide "
            "five dots on a rising line that ends at 144.")
def nucleus(c):
    page(c, FULL, H)
    f = frame(c, (25, 65), (-0.25, 2.5), (1.6, 0.85, 10.2, 5.6))
    f.axes("t", r"k/k(25\,^\circ\mathrm{C})", r"^\circ\mathrm{C}", "", xticks=(25, 35, 45, 55, 65), yticks=(0, 1, 2), yticklabels=("1", "10", "100"), over=0.3)
    f.curve(lambda t: math.log10(line(t)), 25, 65, color=CURVE, width=1.8)
    f.curve(lambda t: 0.0, 25, 65, color=GREY, width=1.8)
    for t, u in UP.items():
        c.point(f(t, math.log10(u)), color=CURVE, r=2.2)
    c.label(f(65, math.log10(144)), r"144", pos="right", color=CURVE, gap=5)
    text(c, *f(41, 1.62), r"N$_2$O$_5$, a molecule", CURVE, "left", gap=0)
    text(c, *f(47, 0.2), "a nucleus", GREY, "right", gap=0)
    text(c, *f(63.5, 0.62), "dots: measured in 1921", CURVE, "left", gap=0, size=SMALL)
