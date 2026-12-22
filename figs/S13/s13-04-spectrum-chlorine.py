"""S13, Chapter 4, fig:iso-spectrum-chlorine. The mass spectrum of chlorine, with the number of the wall table on the same scale."""

from _s13 import page
from _s13_04 import MEAN, WALL, bars

from chb.figlib import FULL, figure

V = float(WALL["Cl"])


@figure("s13-04-spectrum-chlorine", size=(FULL, 2.4), kind="graph",
        alt="A graph with the mass from 34 to 38 u and the share of the atoms in percent. One bar at 34.97 has 75.80 percent and one at 36.97 has "
            "24.20 percent. At 35.45 a dashed line stands, and there is no bar.")
def chlorine(c):
    page(c, FULL, 2.4)
    s = bars(c, "Cl", (2.4, 1.2, 12.0, 5.2), 34, 38, range(34, 39), labels=["75.80", "24.20"], w=0.5)
    c.segment((s(V), 1.2), (s(V), 4.9), color=MEAN, width=1.2, dash="dashed")
    c.text((s(V) + 0.1, 4.6), "35.45: nobody is here", pos="right", gap=0, color=MEAN)
    c.text((2.4, 5.65), "share of the atoms, percent", pos="right", gap=0)
