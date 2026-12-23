"""S13, Chapter 4, fig:iso-peak-is-not-size. One hundred atoms of chlorine and the two bars that they make."""

from _s13 import page
from _s13_04 import HEAVY, LIGHT, bars, field

from chb.figlib import FULL, figure

N = 24


@figure("s13-04-peak-is-not-size", size=(FULL, 2.6), kind="particles",
        alt="On the left a box with 100 atoms of chlorine, 76 light ones and 24 heavy ones, mixed. On the right the two bars that belong to this box: 76 at "
            "the mass 35 and 24 at the mass 37.")
def heights(c):
    page(c, FULL, 2.6)
    field(c, 0.5, 0.9, 10, 10, 0.48, 0.2, N)
    c.text((2.9, 6.05), "100 atoms", pos="center")
    c.text((1.6, 0.5), "76 light", pos="center", color=LIGHT)
    c.text((4.2, 0.5), "24 heavy", pos="center", color=HEAVY)
    c.arrow((5.6, 3.3), (6.7, 3.3), color="ink", width=1.2)
    bars(c, "Cl", (7.8, 1.3, 12.6, 5.4), 34, 38, (35, 36, 37), shares=(76, 24), fixed=0, w=0.6)
    c.text((7.8, 5.85), "how many of the 100", pos="right", gap=0)
