"""P2, Chapter 10, fig:sto-chloride-forms. The forms of dissolved silver over silver chloride against chloride."""

import math

from _p2_10 import LOGK, MARK

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

K = 10 ** LOGK["AgCl"]
BETA = (10 ** 3.27, 10 ** 5.27, 10 ** 5.29, 10 ** 5.51)       # one to four chlorides on one silver ion
SEA = 0.55


def forms(x):
    return [K / x] + [K * b * x ** k for k, b in enumerate(BETA)]


FREE = forms(SEA)[0] / sum(forms(SEA))
assert FREE < 1e-4 and round(sum(forms(SEA)) * 1e5, 1) == 3.9


@figure("p2-10-chloride-forms", size=(FULL, 3.0), kind="graph",
        alt="Log axes, dissolved silver against chloride from 10 to the minus 5 to 1 mole in a litre. The free ion falls in a "
            "straight line. The molecule AgCl is a flat line. The ions with two, three and four chlorides rise, each one "
            "steeper. The thick sum follows the free ion at the left, is lowest near 2 thousandths, and follows the complexes "
            "at the right.")
def chloride_forms(c):
    f = pl.Frame(c, (-5, 0), (-10, -3), box=(0, 0, 18, 8.2))
    f.axes("\\text{chloride}", "\\text{dissolved silver}", xunit="\\text{mol/L}", yunit="\\text{mol/L}", xticks=[-5, -4, -3, -2, -1, 0],
           yticks=[-10, -8, -6, -4], xticklabels=[f"10^{{{k}}}" for k in range(-5, 0)] + ["1"],
           yticklabels=[f"10^{{{k}}}" for k in (-10, -8, -6, -4)])
    us = [-5 + k / 40 for k in range(201)]
    names = ("Ag+", "AgCl", "AgCl2-", "AgCl3^2-", "AgCl4^3-")
    spots = ((-3.25, -7.05), (-4.5, -6.05), (-4.2, -8.1), (-2.75, -8.7), (-1.1, -9.4))
    colours = ("ink", "muted", "#B3372B", "#8A5A00", "#6A3FA0")
    for k, (name, spot, colour) in enumerate(zip(names, spots, colours, strict=True)):
        pts = [(u, math.log10(forms(10 ** u)[k])) for u in us]
        c.path([f(*p) for p in pts if p[1] >= -10], color=colour, width=1.1)
        c.label(f(*spot), ch.tex(name), pos="center", color=colour)
    c.path([f(u, math.log10(sum(forms(10 ** u)))) for u in us], color=MARK, width=2.6)
    c.text(f(-4.3, -4.6), "sum", pos="right", gap=0, color=MARK)
    c.segment(f(math.log10(SEA), -10), f(math.log10(SEA), -3.65), color="muted", width=0.8, dash="dashed")
    c.text(f(math.log10(SEA), -3.3), "sea water", color="muted")
