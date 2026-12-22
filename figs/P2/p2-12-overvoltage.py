"""P2, Chapter 12, fig:cor-overvoltage. The voltage of an electrolyser against its current: a simple model through one point."""

from _p2_12_metal import E_REST, cell, surfaces

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import physics as ph


@figure("p2-12-overvoltage", size=(WIDE, 2.9), kind="graph",
        alt="The voltage against the current for each square centimetre, from 0 to 3 amperes. A dashed line at 1.23 volts "
            "is the least. A model curve rises fast at first and then slowly, through the point 2.0 amperes and 1.9 volts. "
            "Between the dashed line and the curve lie two bands, one for the surfaces and one for the resistance. Two "
            "open points below the curve, at 3.0 amperes and 1.8 and 1.6 volts, are targets.")
def graph(c):
    f = ph.Frame(c, (0, 3.2), (1.0, 2.2), box=(0, 0, 7.6, 4.6))
    f.axes("current", "voltage", xunit="A/cm^2", yunit="V", xticks=[0, 1, 2, 3],
           yticks=[1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2])
    js = [0.0001 * (3.2 / 0.0001) ** (i / 120) for i in range(121)]
    low = [tuple(f(j, surfaces(j))) for j in js]
    top = [tuple(f(j, cell(j))) for j in js]
    c.path([tuple(f(0, E_REST)), *low, tuple(f(3.2, E_REST))], closed=True, color=None, fill=tint("#C2571A", 0.62), layer=BACK)
    c.path([*low, *reversed(top)], closed=True, color=None, fill=tint("#C2571A", 0.82), layer=BACK)
    c.path(top, width=1.5, color="accent")
    c.segment(tuple(f(0, E_REST)), tuple(f(3.2, E_REST)), width=0.9, dash="dashed")
    c.text(tuple(f(3.25, E_REST)), "least: 1.23 V", pos="right", gap=0, size="footnotesize")
    c.text(tuple(f(1.2, 1.40)), "for the two surfaces", size="footnotesize")
    c.text(tuple(f(2.3, 1.72)), "resistance", size="footnotesize")
    f.point(2.0, 1.9)
    c.text(tuple(f(1.95, 1.97)), "cells of 2022", pos="left", gap=0, size="footnotesize")
    for v, name in ((1.8, "goal for 2026"), (1.6, "last goal")):
        c.point(tuple(f(3.0, v)), r=3, hollow=True)
        c.text(tuple(f(3.25, v)), name, pos="right", gap=0, size="footnotesize")
