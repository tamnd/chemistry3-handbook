"""P7, Chapter 3, fig:com-screened-potential. The potential of the bare ion and of the ion in its cloud."""

import math

from _p7 import STRUT, page
from _p7_03 import REACH, bend, names, thick
from _p7_numbers import heat

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LAM, MV = thick(0.01), 1000 * heat()
assert round(bend(LAM, LAM) / (REACH / LAM), 2) == 0.37 and round(MV, 1) == 25.7


@figure("p7-03-screened-potential", size=(FULL, 2.8), kind="graph",
        alt="The potential in millivolts against the distance from 0 to 10 nanometres. The upper, dashed curve is the bare ion: 18 at 1 nm and 6 "
            "at 3 nm. The lower, full curve is the ion in its cloud: 13 at 1 nm, 2 at 3 nm and nearly zero beyond 8 nm.")
def potential(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 10), (0, 1.0), box=(1.4, 1.25, 11.9, 5.9))
    ticks = (0, 5, 10, 15, 20, 25)
    f.axes("", "", "", "", xticks=range(0, 11, 2), yticks=[v / MV for v in ticks], yticklabels=[str(v) for v in ticks], over=0.2)
    names(c, f, "distance from the ion, nm", "potential, mV")
    f.curve(lambda r: REACH / r, REACH, 10, color="ink", dash="dashed", width=1.1)
    f.curve(lambda r: bend(r, LAM), 0.6, 10)
    x = f(10, 0)[0]
    c.segment((x + 0.3, f(0, 0)[1]), (x + 0.3, f(0, 1)[1]), width=0.7)
    for v in (0, 0.25, 0.5, 0.75, 1):
        yy = f(0, v)[1]
        c.segment((x + 0.3, yy), (x + 0.38, yy), width=0.7)
        c.text((x + 0.42, yy), f"{v:g}", pos="right", size="footnotesize", gap=1)
    c.label((x + 0.3, 6.2), r"k_\mathrm{B}T/e", pos="above", gap=0)
    c.segment(f(LAM, 0), f(LAM, 0.62), color="muted", width=0.8, dash="dashed")
    c.label(f(LAM, 0.62), r"\lambda_\mathrm{D} = 3.04\ \mathrm{nm}", pos="above right", gap=1)
    c.text(f(4.6, REACH / 4.6) + (0, 0.05), STRUT + "bare ion", pos="above right", gap=1)
    c.text(f(1.32, 0.11), STRUT + "in its cloud", color="accent")
