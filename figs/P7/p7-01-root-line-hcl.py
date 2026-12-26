"""P7, Chapter 1, fig:mob-root-line-hcl. The molar conductivity of hydrochloric acid against the root of the concentration."""

import math

from _p7 import STRUT, measured, page
from _p7_01 import acid, line_of_three, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, B = line_of_three()


@figure("p7-01-root-line-hcl", size=(FULL, 2.8), kind="graph",
        alt="The molar conductivity of hydrochloric acid, from 390 to 430, against the root of the concentration from 0 to "
            "0.32. The first four points lie on a straight line that falls from 426.0 at the left edge. The points at 0.05 and "
            "0.1 moles in a litre lie above the line.")
def root_line(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 0.34), (370, 440), box=(1.5, 1.2, 10.3, 6.0))
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3), yticks=(370, 380, 390, 400, 410, 420, 430, 440), over=0.2)
    names(c, f, r"$\sqrt{c}$ with $c$ in mol/L", r"$\Lambda$ in $10^{-4}\ \mathrm{S\,m^2/mol}$", up=0.3)
    f.curve(lambda s: A + B * s, 0, 0.33, width=1.2)
    pts = [(math.sqrt(m), v) for m, v in acid() if m <= 0.1]
    assert len(pts) == 7 and all(v > A + B * s for s, v in pts[5:])
    measured(c, [f(s, v) for s, v in pts], r=0.085)
    c.arrow(f(0.029, 434), f(0.002, 427), color="accent", width=0.8)
    c.label(f(0.03, 434.6), r"\Lambda^\circ = 426.0", pos="right", color="accent", gap=1)
    c.text(f(0.316, 391.1) + (0.05, 0.25), STRUT + "0.1 mol/L", pos="above", gap=0)
    c.text(f(0.224, 398.9) + (0.05, 0.25), STRUT + "0.05 mol/L", pos="above", gap=0)
    c.text(f(0.1, 411.9) + (0.1, 0.2), STRUT + "0.01 mol/L", pos="above right", gap=0)
    c.text(f(0.2, 388), STRUT + "the line of the first three points", pos="left", color="accent", gap=0)
