"""P7, Chapter 7, fig:btv-whole-equation. The equation of Butler and Volmer and its two parts."""

import math

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_07 import butler_volmer, heat, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

U = 1000 * heat()
assert round(butler_volmer(0.15), 1) == 18.5 and round(butler_volmer(0.1), 2) == 6.86


@figure("p7-07-whole-equation", size=(FULL, 3.0), kind="graph",
        alt="The current in units of the exchange current against the overpotential from minus 150 to plus 150 millivolts. The thick curve goes from "
            "minus 18.5 through zero to plus 18.5, flat in the middle and steep at both ends. A thin solid line, the oxidation, lies on it at "
            "the right, and a thin dashed line, the reduction, lies on it at the left.")
def whole(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-150, 150), (-20, 20), box=(1.3, 1.25, 10.6, 6.6))
    f.axes("", "", "", "", xticks=(-150, -100, -50, 0, 50, 100, 150), yticks=(-20, -10, 0, 10, 20), over=0.15)
    names(c, f, r"overpotential $\eta$, mV", r"$j/j_0$", down=0.85, up=0.2)
    c.segment(f(-150, 0), f(150, 0), width=0.6)
    f.curve(lambda v: butler_volmer(v / 1000), -150, 150, color="accent", width=2.4)
    f.curve(lambda v: math.exp(0.5 * v / U), -150, 150, color=OXIDIZED, width=0.9)
    f.curve(lambda v: -math.exp(-0.5 * v / U), -150, 150, color=REDUCED, width=0.9, dash="dashed")
    c.text(f(84, 9.5), STRUT + "oxidation", pos="left", color=OXIDIZED, gap=0)
    c.text(f(-84, -9.5), STRUT + "reduction", pos="right", color=REDUCED, gap=0)
    c.text(f(55, -4.5), STRUT + "the sum, thick", pos="right", color="accent", gap=0)
    c.arrow(f(54, -4.0), f(30, 0.75), color="accent", width=0.8)
    c.text(f(150, 18.5) + (0.15, 0), STRUT + r"$+18.5$", pos="right", color="accent", gap=0)
    c.text(f(-150, -18.5) + (0.25, 0.12), STRUT + r"$-18.5$", pos="right", color="accent", gap=0)
