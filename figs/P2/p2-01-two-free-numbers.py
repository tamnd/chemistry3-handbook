"""P2, Chapter 1, fig:eqp-two-free-numbers. Carbon that burns to CO and to CO2: every point of the plane balances."""

import math

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

ALT = ("A graph with the number of CO from 0 to 4 across and the number of CO2 from 0 to 3 up. Filled dots stand where all "
       "coefficients are whole, open dots where half a molecule of oxygen would be needed. Five dots have their "
       "equation: 2 C + O2 gives 2 CO; C + O2 gives CO2; 3 C + 2 O2 gives 2 CO + CO2; 4 C + 3 O2 gives 2 CO + 2 CO2; "
       "6 C + 4 O2 gives 4 CO + 2 CO2 lies on the line through the third.")
SHOWN = [(2, 0), (0, 1), (2, 1), (2, 2)]


def equation(x, y):
    """The coefficients of C and of O2 for x CO and y CO2."""
    return x + y, (x + 2 * y) / 2


@figure("p2-01-two-free-numbers", size=(FULL, 2.7), aspect="auto", alt=ALT, kind="graph")
def two_free_numbers(c):
    f = ph.Frame(c, (0, 5), (0, 3))
    f.axes(ch.tex("CO"), ch.tex("CO2"), "", "", xticks=range(5), yticks=range(4), over=(0.4, 0.3))
    f.curve(lambda x: x / 2, 0, 5, color="accent", n=2)
    for x in range(5):
        for y in range(4):
            if x + y == 0:
                continue
            carbon, oxygen = equation(x, y)
            if oxygen == math.floor(oxygen):
                f.point(x, y, color="accent" if y == x / 2 else "ink")
            else:
                c.point((x, y), hollow=True, color="muted", r=2.0)
    for x, y in SHOWN:
        carbon, oxygen = equation(x, y)
        left = {"C": int(carbon), "O2": int(oxygen)}
        right = {s: n for s, n in (("CO", x), ("CO2", y)) if n}
        ch.conserved(left, right)
        c.label((x + 0.07, y + (-0.22 if y == 1 and x else 0.2)), f"{ch.terms(left)} \\rightarrow {ch.terms(right)}", pos="right", gap=0, size="small", halo=True)
