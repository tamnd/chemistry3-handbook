"""T3, Chapter 6, fig:nrj-ten-degrees. The time of a reaction against the temperature, and the price of two days."""

import math

from _t3 import ENERGY, MASS, WATER, page, words
from _t3_06 import graph, rect, slower, stir, warm
from chb.figlib import FULL, figure


@figure("t3-06-ten-degrees", size=(FULL, 3.0), kind="graph",
        alt="Left a graph with the temperature from 20 to 80 °C and the time in steps of ten. Both lines begin at 48 hours. The "
            "line for the low hill of 50 kilojoules falls to 1.5 hours, the one for the high hill of 80 kilojoules to 11 minutes. "
            "Right two bars: 48 hours of stirring 0.17 megajoules, one warming by 30 degrees 0.13.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.8, 1.35, 7.3, 6.3), (20, 80), (-1, 2), range(20, 81, 20), range(-1, 3), "temperature, °C", "time for the same result",
              yticklabels=["6\\ \\mathrm{min}", "1\\ \\mathrm{h}", "10\\ \\mathrm{h}", "100\\ \\mathrm{h}"])
    for hill, ink, dash in ((50, MASS, "solid"), (80, ENERGY, "dashed")):
        ts = [20 + i for i in range(61)]
        f.curve((ts, [math.log10(48 / slower(hill, t)) for t in ts]), color=ink, width=1.9, dash=dash)
    x, y = f(56, 1.05)
    words(c, x, y, "50 kJ/mol", pos="right", colour=MASS)
    x, y = f(26, -0.25)
    words(c, x, y, "80 kJ/mol", pos="right", colour=ENERGY)
    c.segment((8.6, 1.35), (13.1, 1.35), color="ink", width=1.0)
    for x, mj, ink, t, n in ((9.7, stir(48, 1), WATER, ["stir", "48 h"], "0.17"), (12.0, warm(30, 1), ENERGY, ["warm by", "30 degrees"], "0.13")):
        rect(c, x - 0.55, 1.35, x + 0.55, 1.35 + mj * 22, ink, ink, 0.45, 0.7)
        words(c, x, 1.35 + mj * 22 + 0.3, n)
        words(c, x, 0.7, t)
    words(c, 10.85, 6.72, "MJ for 1 kg of mixture")
