"""P3, Chapter 12, fig:ext-k-from-table. The water-gas reaction from 298 to 1500 K: energy, constant, mixture."""

import math

from _p3_12 import GAS, GIBBS, KELVIN, constant, dot, page, ph, share, shift, tex, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
T = 1000
GRID = [t for t in KELVIN if 298 < t <= 1500]


@figure("p3-12-k-from-table", size=(FULL, 2.9), kind="graph",
        alt="Three panels. The standard Gibbs energy climbs nearly in a straight line from minus 28.6 kJ/mol at 298 K to plus 11.8 at 1500 K "
            "and passes zero at 1097 K. The constant falls on a scale of powers of ten from 100,000 to 0.39. The mixture from one mole of each gas at 1000 "
            "K has 27 percent of each product and 23 percent of each reactant.")
def from_table(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (200, 1500), (-30, 15), box=(1.05, 1.0, 4.65, 6.3))
    f.axes("T", "\\Delta G^\\circ", "K", "kJ/mol", xticks=(500, 1000, 1500), yticks=(-30, -20, -10, 0, 10), over=0.2)
    c.segment(f(200, 0), f(1500, 0), width=0.7)
    f.curve((GRID, [shift(t) for t in GRID]), color=GIBBS, width=1.8)
    dot(c, f(T, shift(T)))
    g = ph.Frame(c, (200, 1500), (-1, 5.3), box=(6.75, 1.0, 9.9, 6.3))
    g.axes("T", "K", "K", "", xticks=(500, 1000, 1500), yticks=range(-1, 6), yticklabels=("0.1", "1", "10", "100", "1000", "10⁴", "10⁵"), over=0.2)
    c.segment(g(200, 0), g(1500, 0), width=0.7)
    fine = [298.15 + k * (1500 - 298.15) / 200 for k in range(201)]
    g.curve((fine, [math.log10(constant(shift(t), t)) for t in fine]), color=GIBBS, width=1.8)
    dot(c, g(T, math.log10(constant(shift(T), T))))
    x = share(constant(shift(T), T))
    assert round(100 * x / 2) == 27 and round(100 * (1 - x) / 2) == 23
    y, k = 1.0, 5.3
    for gas, n in (("CO", 1 - x), ("H2O", 1 - x), ("CO2", x), ("H2", x)):
        c.path([(11.5, y), (12.4, y), (12.4, y + k * n / 2), (11.5, y + k * n / 2)], closed=True, color=GAS[gas], width=0.8, fill=tint(GAS[gas], 0.55))
        c.text((11.95, y + k * n / 4), tex(gas), color=GAS[gas])
        y += k * n / 2
    words(c, (11.95, 6.3), "1000 K", pos="above", gap=4)
    words(c, (11.95, 0.62), "the mixture")
