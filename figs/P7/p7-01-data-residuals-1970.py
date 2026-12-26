"""P7, Chapter 1, fig:mob-data-residuals-1970. What the line says, minus the table."""

import math

from _p7 import STRUT, measured, page, tint
from _p7_01 import acid, line_of_three, names

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

A, B = line_of_three()
ROWS = [(m, v, A + B * math.sqrt(m) - v) for m, v in acid() if m <= 0.1]
OUT = [m for m, v, d in ROWS if abs(d) > 0.005 * v]
assert OUT == [0.05, 0.1] and round(ROWS[-1][2], 1) == -13.4


@figure("p7-01-data-residuals-1970", size=(FULL, 2.7), kind="graph",
        alt="The difference between the line and the table, from plus 4 to minus 14, against the root of the concentration. The "
            "first three points are at zero. The points at 0.005 and 0.01 moles in a litre are a little below zero, inside a "
            "grey band. The points at 0.05 and 0.1 lie far below the band, at minus 7 and minus 13.4.")
def residuals(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 0.34), (-15, 4), box=(1.3, 1.15, 10.2, 5.8))
    s = [0.34 * k / 60 for k in range(61)]
    v = [A + B * x for x in s]
    c.path([*[f(x, 0.005 * y) for x, y in zip(s, v, strict=True)], *[f(x, -0.005 * y) for x, y in reversed(list(zip(s, v, strict=True)))]],
           closed=True, color=None, fill=tint("#6B7280", 0.75), layer=BACK)
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3), yticks=(-15, -10, -5, 0), over=0.2)
    names(c, f, r"$\sqrt{c}$ with $c$ in mol/L", r"line minus table, in $10^{-4}\ \mathrm{S\,m^2/mol}$", up=0.3)
    c.segment(f(0, 0), f(0.34, 0), color="ink", width=0.8)
    measured(c, [f(math.sqrt(m), d) for m, _, d in ROWS], r=0.09)
    c.text(f(0.34, 0) + (0.2, 0), STRUT + "half a percent", pos="right", gap=0)
    for m, _, d in ROWS[4:]:
        c.text(f(math.sqrt(m), d) + (-0.2, -0.1), STRUT + f"{m:g} mol/L", pos="left", gap=0)
