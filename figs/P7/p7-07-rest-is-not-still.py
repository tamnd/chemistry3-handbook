"""P7, Chapter 7, fig:btv-rest-is-not-still. Two currents and their sum close to rest."""

import math

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_07 import butler_volmer, heat, names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

U = 1000 * heat()


def out(mv):
    return math.exp(0.5 * mv / U)


def back(mv):
    return -math.exp(-0.5 * mv / U)


assert round(back(-40), 2) == -2.18 and round(out(-40), 2) == 0.46 and abs(out(30) + back(30) - butler_volmer(0.03)) < 1e-9


@figure("p7-07-rest-is-not-still", size=(FULL, 2.9), kind="graph",
        alt="Three curves against the overpotential from minus 50 to plus 50 millivolts, in units of the exchange current. The oxidation is above "
            "zero and grows to the right, the reduction is below zero and grows to the left. At zero they are plus 1 and minus 1. Their sum "
            "is a thick line that passes through zero there.")
def still(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (-50, 50), (-3, 3), box=(1.3, 1.25, 10.0, 6.3))
    f.axes("", "", "", "", xticks=(-40, -20, 0, 20, 40), yticks=(-3, -2, -1, 0, 1, 2, 3), over=0.15)
    names(c, f, r"overpotential $\eta$, mV", r"current density, in units of $j_0$", down=0.85, up=0.2)
    c.segment(f(-50, 0), f(50, 0), width=0.6)
    f.curve(out, -50, 50, color=OXIDIZED, width=1.2)
    f.curve(back, -50, 50, color=REDUCED, width=1.2, dash="dashed")
    f.curve(lambda v: out(v) + back(v), -50, 50, color="accent", width=2.0)
    for y, ink in ((1, OXIDIZED), (0, "accent"), (-1, REDUCED)):
        c.circle(f(0, y), 0.08, color=ink, fill=ink, width=0.4, layer=MARK)
    c.text(f(50, out(50)) + (0.2, 0.12), STRUT + "oxidation", pos="right", color=OXIDIZED, gap=0)
    c.text(f(50, out(50) + back(50)) + (0.2, -0.12), STRUT + "what a meter shows", pos="right", color="accent", gap=0)
    c.text(f(50, back(50)) + (0.2, 0), STRUT + "reduction", pos="right", color=REDUCED, gap=0)
