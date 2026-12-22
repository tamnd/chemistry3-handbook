"""F1, Chapter 12, fig:apx-prob-regions. Four solutions of weak acids on a map of pKa and concentration."""

import math

from _f1_12 import EXACT
from _f1_12d import FOUR

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-12-prob-regions", size=(WIDE, 3.1), kind="graph",
        alt="A map with the pKa from 1 to 11 to the right and the concentration from 0.00001 to 1 mol/L upwards, in powers of ten. A is at 4.76 and 0.1. "
            "B is at 2.0 and 0.01. C is at 3.16 and 1. D is at 9.25 and 0.00001.")
def prob_regions(c):
    f = ph.Frame(c, (1, 11.4), (-5.6, 0.5), box=(0, 0, 13.4, 9.4))
    f.axes("", "", "", "", xticks=tuple(range(1, 12)), yticks=(-5, -4, -3, -2, -1, 0),
           yticklabels=("0.00001", "0.0001", "0.001", "0.01", "0.1", "1"), over=0.25, grid=True)
    c.label((13.9, 0), r"\mathrm{p}K_\mathrm{a}", pos="right", gap=0)
    c.text((0.3, 10.1), "mol/L", pos="right", gap=0)
    for name, (p, conc) in FOUR.items():
        q = f(p, math.log10(conc))
        c.points([q], color=EXACT, r=3.6)
        c.text(q, name, pos="right", gap=6, color=EXACT)
