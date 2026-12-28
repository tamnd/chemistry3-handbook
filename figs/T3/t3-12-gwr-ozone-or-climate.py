"""T3, Chapter 12, fig:gwr-gwr-ozone-or-climate. Three cooling gases by their harm to ozone and by their warming. The numbers stand in refs/epaods2026 and refs/ukfactors2025."""

from _t3 import GREY, MASS, WRONG, page, words
from _t3_03 import Paper
from _t3_12 import SULFUR

from chb.figlib import FULL, figure

G = (("CFC-12", 1.0, 10200, WRONG), ("HCFC-22", 0.055, 1760, SULFUR), ("HFC-134a", 0.0, 1300, MASS))


@figure("t3-12-gwr-ozone-or-climate", size=(FULL, 3.2), kind="graph",
        alt="A graph with two axes. CFC-12 stands high on the right, at 1 for ozone and 10,200 for warming. HCFC-22 is at 0.055 and "
            "1760, and HFC-134a at 0 and 1300. Two arrows lead from the first to the second and to the third.")
def views(c):
    page(c, FULL, 3.2)
    f = Paper(c, (1.9, 12.4), (1.65, 7.0), (0, 1.1), (0, 12000))
    f.bottom([0, 0.2, 0.4, 0.6, 0.8, 1], "harm to ozone, with CFC-11 as 1")
    f.left([0, 3000, 6000, 9000, 12000], "kg of CO$_2$ that warm as much as 1 kg of the gas", names=["0", "3000", "6000", "9000", "12{,}000"], grid=True)
    at = [f.at(o, w) for _, o, w, _ in G]
    c.arrow((at[0][0] - 0.2, at[0][1] - 0.12), (at[1][0] + 0.2, at[1][1] + 0.12), color=GREY, width=1.1)
    for (name, _, w, ink), p in zip(G, at):
        c.circle(p, 0.13, fill=ink, color=ink)
    words(c, at[0][0] - 0.3, at[0][1] + 0.35, "CFC-12: 10,200", pos="left", colour=WRONG)
    words(c, at[1][0] + 0.9, at[1][1] - 0.02, "HCFC-22: 1760", pos="right", colour=SULFUR)
    c.segment((at[1][0] + 0.2, at[1][1]), (at[1][0] + 0.8, at[1][1]), color=SULFUR, width=0.6)
    words(c, at[2][0] + 1.42, at[2][1] - 0.32, "HFC-134a: 1300", pos="right", colour=MASS)
    c.segment((at[2][0] + 0.18, at[2][1] - 0.04), (at[2][0] + 1.33, at[2][1] - 0.32), color=MASS, width=0.6)
    assert G[0][2] / G[2][2] > 7.8
