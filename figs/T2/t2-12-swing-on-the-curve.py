"""T2, Chapter 12, fig:mbr-swing-on-the-curve. The swing of the pressure and the swing of the temperature on the loading curves of the zeolite."""

from _t2 import HEAT, MARK, MOLECULES, WATER, page, says, words
from _t2_01 import graph
from _t2_12 import SALT, ZEO, carbon, held

from chb.figlib import FULL, figure


@figure("t2-12-swing-on-the-curve", size=(FULL, 2.9), kind="graph",
        alt="Two curves of the loading of zeolite with carbon dioxide against the pressure from 0 to 2 bar, at 21 and at 100 "
            "degrees. An arrow along the cold curve goes from 4.23 at 1 bar down to 2.71 at 0.1 bar. A second arrow falls straight "
            "down at 1 bar to 1.90 on the warm curve.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.5, 9.0, 6.3), (0, 2), (0, 5), [0, 0.1, 0.5, 1, 1.5, 2], [0, 1, 2, 3, 4, 5], "pressure of carbon dioxide in bar", "mol for each kg of zeolite")
    P = [2 * (i / 120) ** 2 for i in range(121)]
    c.path([g(p, held(ZEO, "CO2", p)) for p in P], color=WATER, width=1.8)
    c.path([g(p, held(ZEO, "CO2", p, 100)) for p in P], color=HEAT, width=1.8)
    hi, lo, warm = (held(ZEO, "CO2", 1), held(ZEO, "CO2", 0.1), held(ZEO, "CO2", 1, 100))
    assert (round(round(hi, 2) - round(lo, 2), 2), round(round(hi, 2) - round(warm, 2), 2)) == (1.52, 2.33)
    Q = [0.93 - 0.79 * i / 60 for i in range(61)]
    c.path([(g(p, 0)[0] + 0.05, g(0, held(ZEO, "CO2", p))[1] + 0.27) for p in Q], color=MOLECULES, width=2.0, arrow="->", layer=MARK)
    c.arrow((g(1, 0)[0], g(0, hi)[1] - 0.12), (g(1, 0)[0], g(0, warm)[1] + 0.12), color=SALT, width=2.0, layer=MARK)
    for p, q in ((1, hi), (0.1, lo), (1, warm)):
        c.circle(g(p, q), 0.1, fill="ink", color="ink", layer=MARK)
    words(c, *g(1.04, 3.0), ["swing of the temperature:", "2.33 mol/kg back"], pos="right", colour=SALT)
    words(c, 9.25, g(0, 3.75)[1], ["swing of the pressure,", "along the curve:", "1.52 mol/kg back"], pos="right", colour=MOLECULES)
    words(c, 9.25, g(0, 4.75)[1], "21 °C", pos="right", colour=WATER)
    words(c, 9.25, g(0, 2.45)[1], ["100 °C (a model)"], pos="right", colour=HEAT)
    says(c, 13.2, 0.35, "computed")
