"""P7, Chapter 7, fig:btv-three-regions. One curve on a logarithmic axis, with the two short forms."""

import math

from _p7 import STRUT, WATER, page, tint
from _p7_07 import BACK, butler_volmer, heat, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

U = 1000 * heat()
LOW, HIGH = 29.0, 78.0                                                         # mV, both short forms are 5 percent wrong here


def off(short, v):
    return abs(short / butler_volmer(v / 1000) - 1)


assert abs(off(LOW / U, LOW) - 0.05) < 0.004 and abs(off(math.exp(0.5 * HIGH / U), HIGH) - 0.05) < 0.002


@figure("p7-07-three-regions", size=(FULL, 3.0), kind="graph",
        alt="The current in units of the exchange current on an axis with powers of ten from 0.01 to 100, against the overpotential from 0 to 200 "
            "millivolts. The thick curve comes from the lower left, bends, and becomes a straight line to the upper right. A dashed line, "
            "the straight-line form, follows it up to 29 millivolts. A dotted line, one exponential, follows it from 78 millivolts on. The "
            "space between is tinted.")
def regions(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 200), (-2, 2), box=(1.5, 1.25, 12.6, 6.4))
    c.path([f(LOW, -2), f(HIGH, -2), f(HIGH, 2), f(LOW, 2)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200), yticks=(-2, -1, 0, 1, 2), yticklabels=("0.01", "0.1", "1", "10", "100"), over=0.15)
    names(c, f, r"overpotential $\eta$, mV", r"$j/j_0$, each step a factor of ten", down=0.85, up=0.2)
    xs = [0.3 + 199.7 * (k / 300) ** 2 for k in range(301)]
    f.curve((xs, [math.log10(butler_volmer(v / 1000)) for v in xs]), color="accent", width=2.2)
    f.curve((xs, [math.log10(v / U) for v in xs]), color="ink", width=1.0, dash="dashed")
    f.curve((xs, [math.log10(math.exp(0.5 * v / U)) for v in xs]), color="ink", width=1.2, dash="dotted")
    c.text(f(LOW / 2, 1.6), STRUT + "line", pos="center")
    c.text(f((LOW + HIGH) / 2, 1.6), STRUT + "whole equation", pos="center")
    c.text(f(120, 1.6), STRUT + "one exponential", pos="center")
    c.text(f(LOW, -1.75), STRUT + " 29 mV", pos="right", gap=2)
    c.text(f(HIGH, -1.75), STRUT + " 78 mV", pos="right", gap=2)
    c.text(f(150, 0.55), STRUT + "dashed: the line", pos="right", gap=0)
    c.text(f(8, 0.83), STRUT + "dotted: one exponential", pos="right", gap=0)
