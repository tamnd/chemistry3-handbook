"""F1, Chapter 3, fig:bal-prob-covered. The table of a combustion with a stain over the first column."""

import math

from _f1_03 import BLUE, check, grid, table

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

SPECIES = ("C4H10O", "O2", "CO2", "H2O")
NU = check(SPECIES, (-1, -6, 4, 5), ("C", "H", "O"))
STAIN = "#8A6A48"


@figure("f1-03-prob-covered", size=(FULL, 1.9), kind="drawing",
        alt="A table with the columns X, O2, CO2 and H2O and the rows C, H and O. A brown stain covers the column of X. The others are 0 0 2, 1 0 2 and 0 2 1. "
            "Beside it stands the column of numbers -1, -6, 4, 5.")
def prob_covered(c):
    A = [["" if j == 0 else a for j, a in enumerate(r)] for r in table(SPECIES, ("C", "H", "O"))]
    grid(c, (3.0, 3.6), A, dx=1.6, dy=1.0, heads=[r"\mathrm{X}"] + [ch.tex(s) for s in SPECIES[1:]], names=[r"\mathrm{C}", r"\mathrm{H}", r"\mathrm{O}"],
         gap=0.6, head_gap=1.1)
    blob = [(3.0 + (0.68 + 0.07 * math.sin(5 * t) + 0.05 * math.cos(3 * t)) * math.cos(t), 2.6 + (1.42 + 0.1 * math.sin(4 * t)) * math.sin(t))
            for t in (2 * math.pi * k / 72 for k in range(72))]
    c.polygon(blob, fill=tint(STAIN, 0.25), color=STAIN, width=1.0)
    grid(c, (12.0, 4.0), [[v] for v in NU], dy=0.93, shade={(i, 0): BLUE for i in range(4)})
    for i, s in enumerate((r"\mathrm{X}",) + tuple(ch.tex(s) for s in SPECIES[1:])):
        c.label((13.1, 4.0 - 0.93 * i), s, pos="right", gap=0)
    c.view(0.6, 16.0, 0.6, 5.2)
