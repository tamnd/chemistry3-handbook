"""P3, Chapter 10, fig:mix-g-of-mixing. G, H and -TS for 1 mol of an ideal mixture at 35 °C."""

import math

from _p3 import ENTROPY, GIBBS, HEAT, page
from _p3_10 import R, T, pl

from chb.figlib import FULL, figure

H = 2.9


def g(x):
    return R * T / 1000 * sum(z * math.log(z) for z in (x, 1 - x) if z > 0)


assert round(g(0.5), 2) == -1.78


@figure("p3-10-g-of-mixing", size=(FULL, H), kind="graph",
        alt="Kilojoules per mole against the mole fraction for an ideal mixture at 35 degrees Celsius. The enthalpy of mixing is a "
            "level line at zero. T times the entropy is an arch above it, 1.78 in the middle. The Gibbs energy is the same arch "
            "turned down, with minus 1.78 in the middle, and it starts straight down at both ends.")
def g_of_mixing(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (-2, 2), box=(1.2, 0.6, 9.2, 6.4))
    f.axes(r"x_{\mathrm{A}}", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(-2, -1, 0, 1, 2), xat=-2)
    c.text((1.4, 6.85), "kJ for 1 mol of mixture", pos="right")
    f.curve(lambda x: 0, color=HEAT, width=1.3)
    f.curve(lambda x: -g(x), color=ENTROPY, dash="dashed", n=400)
    f.curve(g, color=GIBBS, n=400)
    c.text(f(0.5, 1.78) + (0, -0.15), "1.78", pos="below", color=ENTROPY)
    c.text(f(0.5, -1.78) + (0, 0.15), "−1.78", pos="above", color=GIBBS)
    for y, words, colour in ((1.1, r"$T\Delta_{\mathrm{mix}}S$, the ways", ENTROPY), (0, r"$\Delta_{\mathrm{mix}}H$, no heat", HEAT),
                             (-1.1, r"$\Delta_{\mathrm{mix}}G = -T\Delta_{\mathrm{mix}}S$", GIBBS)):
        c.text(f(1, y) + (0.12, 0), words, pos="right", color=colour)
