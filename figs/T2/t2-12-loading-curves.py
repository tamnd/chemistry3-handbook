"""T2, Chapter 12, fig:mbr-loading-curves. Loadings of two solids with two gases at 21 °C, from the equations of the data set T2/loading-curves."""

from _t2 import MOLECULES, page, says, words
from _t2_01 import graph
from _t2_12 import CARBON, COAL, ZEO, carbon, held, nitrogen

from chb.figlib import FULL, figure


@figure("t2-12-loading-curves", size=(FULL, 2.9), kind="graph",
        alt="Four curves of the loading against the pressure from 0 to 5 bar. Carbon dioxide on zeolite rises steeply to 4.2 at 1 "
            "bar and then slowly to 5. Carbon dioxide on carbon rises more slowly and also reaches 5. The two curves for nitrogen "
            "stay below 1.3.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.5, 9.3, 6.3), (0, 5), (0, 6), [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, 6], "pressure of the gas in bar", "mol of gas for each kg of solid")
    P = [5 * (i / 120) ** 2 for i in range(121)]
    for solid, gas, ink, dash in ((ZEO, "CO2", MOLECULES, "solid"), (COAL, "CO2", CARBON, "solid"), (ZEO, "N2", MOLECULES, "dashed"), (COAL, "N2", CARBON, "dashed")):
        c.path([g(p, held(solid, gas, p)) for p in P], color=ink, width=2.0, dash=dash)
    ends = {(s, q): held(s, q, 5) for s in (ZEO, COAL) for q in ("CO2", "N2")}
    words(c, *g(0.75, 4.75), "zeolite", colour=MOLECULES)
    words(c, *g(2.3, 2.75), "carbon", colour=CARBON)
    words(c, 9.55, g(0, 5.05)[1], ["solid lines:", "carbon dioxide"], pos="right")
    words(c, 9.55, g(0, 1.3)[1], ["dashed lines:", "nitrogen"], pos="right")
    words(c, 9.55, g(0, 3.2)[1], ["green: zeolite 13X", "grey: activated", "carbon"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed from a fit to measurements")
