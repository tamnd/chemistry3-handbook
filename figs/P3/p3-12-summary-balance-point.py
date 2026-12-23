"""P3, Chapter 12, fig:ext-summary. From a table to a mixture, on a map of ideas."""

from _p3_12 import GIBBS, page
from _p3_ideas import box, link

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-12-summary-balance-point", size=(FULL, 3.1), kind="drawing",
        alt="A map of ideas. The table gives the standard Gibbs energy, which sets the tilt of the road. Mixing bends the road to a valley. The slope of the road "
            "is the Gibbs energy of reaction; the quotient says where the mixture is. At the lowest point the slope is zero and the quotient is K. "
            "K then gives the mixture at balance.")
def summary(c):
    page(c, FULL, 3.1)
    top, mid, low = 6.95, 4.1, 1.1
    table = box(c, 1.75, top, 2.9, 1.0, ["a table of", "formation energies"])
    start = box(c, 6.7, top, 2.6, 1.0, "$\\Delta G^\\circ$", GIBBS)
    k = box(c, 11.5, top, 2.9, 1.0, "$K = \\mathrm{e}^{-\\Delta G^\\circ/RT}$", GIBBS, strong=True)
    mix = box(c, 1.75, mid, 2.9, 1.0, ["mixing"])
    road = box(c, 6.7, mid, 3.0, 1.1, ["the road $G_\\mathrm{sys}(\\xi)$", "is a valley"], GIBBS, strong=True)
    rest = box(c, 11.5, mid, 2.9, 1.1, ["the lowest point:", "$\\Delta G = 0$"], GIBBS)
    now = box(c, 1.75, low, 2.9, 1.0, ["the mixture now:", "$Q_\\mathrm{r}$"])
    slope = box(c, 6.7, low, 3.6, 1.0, "$\\Delta G = \\Delta G^\\circ + RT\\ln Q_\\mathrm{r}$", GIBBS)
    which = box(c, 11.5, low, 2.9, 1.0, ["below zero: on,", "above zero: back"])
    link(c, table, start)
    link(c, start, k)
    link(c, start, road, "sets the tilt")
    link(c, mix, road, "bends")
    link(c, road, rest)
    link(c, rest, k, "$Q_\\mathrm{r} = K$", side=1, back=True)
    link(c, now, slope)
    link(c, road, slope, "its slope", side=1)
    link(c, slope, which)
