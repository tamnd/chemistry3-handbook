"""P7, Chapter 4, fig:lay-sheet-and-cloud. Both ions in front of a wall in 0.01 mol/L, for 25, 50 and 100 mV."""

import math

from _p7 import ANION, CATION, STRUT, page, tint
from _p7_04 import fall, names, thick
from _p7_numbers import heat

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

C = 0.01
XS = [0.05 * k for k in range(201)]                                         # nm


def ratio(phi0, sign):
    return [math.exp(-sign * fall(phi0, C, x) / heat()) for x in XS]


def part(phi0):
    """The part of the charge that the extra minus ions carry."""
    y = phi0 / (2 * heat())
    more, less = math.exp(y) - 1, 1 - math.exp(-y)
    return more / (more + less)


assert round(thick(C), 2) == 3.04 and [round(100 * part(v)) for v in (0.025, 0.1)] == [62, 88]
assert round(math.exp(0.05 / heat()), 1) == 7.0


@figure("p7-04-sheet-and-cloud", size=(FULL, 2.6), kind="graph",
        alt="Three graphs of the concentration of both ions against the distance from 0 to 10 nanometres, in units of the middle of the water. At the "
            "wall the minus ions have 2.6, 7 and 49, and the plus ions 0.38, 0.14 and 0.02. Beyond 8 nanometres both are near 1.")
def cloud_of_two(c):
    page(c, FULL, 2.6)
    for k, (mv, top, ticks) in enumerate(((25, 3, (0, 1, 2, 3)), (50, 8, (0, 2, 4, 6, 8)), (100, 50, (0, 10, 20, 30, 40, 50)))):
        x0 = 1.0 + 4.3 * k
        f = ph.Frame(c, (0, 10), (0, top), box=(x0, 1.3, x0 + 3.3, 5.0))
        more, less = ratio(mv / 1000, -1), ratio(mv / 1000, 1)
        c.path([f(0, 1), *(f(x, v) for x, v in zip(XS, more, strict=True)), f(10, 1)], closed=True, color=None, fill=tint(ANION, 0.8), layer=BACK)
        c.path([f(0, 1), *(f(x, v) for x, v in zip(XS, less, strict=True)), f(10, 1)], closed=True, color=None, fill=tint(CATION, 0.8), layer=BACK)
        f.axes("", "", "", "", xticks=(0, 5, 10), yticks=ticks, over=0.12)
        names(c, f, "distance, nm", "concentration, far away = 1" if k == 0 else "", up=0.6)
        c.text((x0 + 1.75, 5.25), STRUT + f"{mv} mV")
        f.curve((XS, more), color=ANION, width=1.6)
        f.curve((XS, less), color=CATION, width=1.4, dash="dashed")
        c.segment(f(0, 1), f(10, 1), width=0.6, color="muted")
        if k == 0:
            c.text(f(3.1, 2.25), STRUT + "minus ions", color=ANION, pos="right", gap=0)
            c.text(f(3.1, 0.35), STRUT + "plus ions", color=CATION, pos="right", gap=0)
