"""P7, Chapter 7, fig:btv-opening-fuel-cell-curve. The voltage of a fuel cell against the current, on two axes."""

import math

from _p7 import STRUT, measured, page
from _p7_07 import loads, minor, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOTS = loads()
assert len(DOTS) == 15 and round(DOTS[0][0], 3) == 0.033 and round(DOTS[-1][0], 1) == 1.8


@figure("p7-07-opening-fuel-cell-curve", size=(FULL, 2.8), kind="graph",
        alt="Two panels with the same fifteen dots, voltage from 0.6 to 0.9 volts. Left, against the current density from 0 to 1.8 amperes for each "
            "square centimetre: the dots fall steeply at first and then along a nearly straight line. Right, against the same current on an "
            "axis with powers of ten: they begin nearly straight and bend down at the right end.")
def opening(c):
    page(c, FULL, 2.8)
    ys = (600, 700, 800, 900)
    f = ph.Frame(c, (0, 2), (600, 900), box=(1.2, 1.35, 6.3, 6.0))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=ys, yticklabels=("0.6", "0.7", "0.8", "0.9"), over=0.15)
    names(c, f, "current density, A/cm²", "voltage of one cell, V", down=0.85, up=0.25)
    measured(c, [f(j, u) for j, u in DOTS], colour="accent")
    g = ph.Frame(c, (-2, 0.4), (600, 900), box=(7.9, 1.35, 13.0, 6.0))
    minor(c, g, -2, 0, top=840)
    g.axes("", "", "", "", xticks=(-2, -1, 0), xticklabels=("0.01", "0.1", "1"), yticks=ys, yticklabels=("0.6", "0.7", "0.8", "0.9"), over=0.15)
    names(c, g, "current density, A/cm²", "voltage of one cell, V", down=0.85, up=0.25)
    measured(c, [g(math.log10(j), u) for j, u in DOTS], colour="accent")
    c.text((3.9, 5.3), STRUT + "equal steps add", pos="center")
    for y, words in ((5.65, "equal steps"), (5.2, "multiply")):
        c.text((11.09, y), STRUT + words, pos="center")
