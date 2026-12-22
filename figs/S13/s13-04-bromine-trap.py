"""S13, Chapter 4, fig:iso-bromine-trap. Bromine: the mean is nearly 80, and no atom has the mass number 80."""

from _s13 import page
from _s13_04 import MEAN, WALL, bars

from chb.figlib import FULL, figure

V = float(WALL["Br"])
assert WALL["Br"] == "79.904"


@figure("s13-04-bromine-trap", size=(FULL, 2.2), kind="graph",
        alt="The mass spectrum of bromine from 78 to 82 u. One bar at 78.92 has 50.65 percent and one at 80.92 has 49.35 percent. A dashed line at "
            "79.90 stands between them, where there is no bar.")
def bromine(c):
    page(c, FULL, 2.2)
    s = bars(c, "Br", (2.4, 1.2, 12.0, 4.6), 78, 82, range(78, 83), full=60, labels=["50.65", "49.35"], w=0.5)
    c.segment((s(V), 1.2), (s(V), 4.2), color=MEAN, width=1.2, dash="dashed")
    for y, words in ((3.2, "the wall:"), (2.75, "79.90,"), (2.0, "and no"), (1.55, "atom")):
        c.text((s(V) + 0.15, y), words, pos="right", gap=0, color=MEAN)
    c.text((2.4, 5.1), "share of the atoms, percent", pos="right", gap=0)
