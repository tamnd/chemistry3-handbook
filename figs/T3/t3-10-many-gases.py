"""T3, Chapter 10, fig:lca-many-gases. Three gases by mass and by climate."""

from _t3 import GONE, GREY, MASS, WATER, page, says, words
from _t3_10 import GASES, GWP, bar

from chb.figlib import figure


@figure("t3-10-many-gases", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Two groups of three bars for product P. Left, by mass: carbon dioxide 2.0 kilograms, methane 0.100, nitrous oxide 0.004. Right, by climate: 2.0, 2.8 and 1.06 kilograms of carbon dioxide equivalent. Between them the factors 1, 28 and 265.")
def fig(c):
    page(c, 5.3, 3.0)
    names = (("CO2", "CO$_2$", MASS), ("CH4", "methane", GONE), ("N2O", "N$_2$O", WATER))
    k = 1.35
    for y0, (g, t, ink) in zip((5.0, 3.35, 1.7), names):
        m = GASES["P"][g]
        words(c, 1.7, y0 + 0.45, t, pos="left")
        bar(c, 1.9, y0, max(m * k, 0.02), 0.9, ink)
        words(c, 1.9 + m * k + 0.12, y0 + 0.45, f"{m:.3f} kg" if m < 1 else f"{m:.1f} kg", pos="right")
        words(c, 7.0, y0 + 0.45, f"$\\times\\ {GWP[g]}\\ =$")
        bar(c, 8.2, y0, m * GWP[g] * k, 0.9, ink, hatch=g != "CO2")
        words(c, 8.2 + m * GWP[g] * k + 0.12, y0 + 0.45, f"{m * GWP[g]:.2f}", pos="right")
    words(c, 3.4, 6.7, "by the scale")
    words(c, 7.0, 6.7, "factor")
    words(c, 10.3, 6.7, "by climate, kg CO$_2$e")
    c.segment((1.9, 1.5), (1.9, 6.2), width=0.8)
    c.segment((8.2, 1.5), (8.2, 6.2), width=0.8)
    words(c, 12.9, 1.15, "together 5.86", pos="left")
    says(c, 13.2, 0.4, "invented masses, factors for 100 years")
