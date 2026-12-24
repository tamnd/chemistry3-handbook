"""P7, Chapter 3, fig:com-opening-missing-acid. What went into the water and what the cell counts (Bates and Bower 1954)."""

import math

from _p7 import STRUT, measured, page
from _p7_03 import gaps, names
from _p7_numbers import heat

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COUNT = {m: 100 * math.exp(-g / (2000 * heat())) for m, g in gaps() if m in (0.001, 0.005, 0.01, 0.05, 0.1)}
assert [round(v, 1) for v in COUNT.values()] == [96.6, 92.9, 90.5, 83.1, 79.7]


def hundred(c, x, y, full, step=0.33, r=0.115):
    """A square of ten by ten parts with its upper left corner at (x, y): the first `full` are filled, the others are open rings."""
    for k in range(100):
        p = (x + step * (k % 10), y - step * (k // 10))
        c.circle(p, r, color="accent" if k < full else "muted", width=0.8, fill="accent" if k < full else "white")


@figure("p7-03-opening-missing-acid", size=(FULL, 2.35), kind="graph",
        alt="Left: two squares of a hundred dots. In the first one, into the water, all are filled. In the second one, the cell counts, 80 "
            "are filled and 20 are empty rings. Right: the part that the cell counts against the molality. It falls from 96.6 percent at "
            "0.001 to 79.7 percent at 0.1 mol/kg.")
def missing(c):
    page(c, FULL, 2.35)
    hundred(c, 0.4, 4.75, 100)
    hundred(c, 4.3, 4.75, 80)
    c.text((1.89, 5.3), STRUT + "into the water")
    c.text((5.79, 5.3), STRUT + "the cell counts")
    c.text((1.89, 1.15), STRUT + "100 parts")
    c.text((5.79, 1.15), STRUT + "80 parts")
    c.text((3.85, 0.55), STRUT + "0.10 mol/kg of the acid")
    f = ph.Frame(c, (-3.2, -0.8), (70, 100), box=(8.9, 1.3, 12.8, 4.9))
    f.axes("", "", "", "", xticks=(-3, -2, -1), xticklabels=["0.001", "0.01", "0.1"], yticks=(70, 80, 90, 100), over=0.15)
    names(c, f, "molality, mol/kg", "counted, percent", down=0.8, up=0.2)
    measured(c, [f(math.log10(m), v) for m, v in COUNT.items()], "accent", r=0.09)
