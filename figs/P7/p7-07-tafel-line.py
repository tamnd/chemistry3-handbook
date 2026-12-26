"""P7, Chapter 7, fig:btv-tafel-line. The size of the overpotential against the logarithm of the current, invented readings."""

import math

from _p7 import STRUT, invented, page
from _p7_07 import TAFEL, butler_volmer, minor, names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

J0 = 1.0                                                              # microampere for each square centimetre
READINGS = [(math.log10(-J0 * butler_volmer(-v / 1000)), v) for v in (10, 20, 40, 70, 110, 150, 200, 250, 300, 350, 400)]
assert abs(READINGS[-1][1] - TAFEL * READINGS[-1][0]) < 0.1 and READINGS[1][1] > 20 - 1e-9 > TAFEL * READINGS[1][0]


@figure("p7-07-tafel-line", size=(FULL, 3.0), kind="graph",
        alt="The size of the overpotential from 0 to 400 millivolts against the current density on an axis with powers of ten from 0.1 to 10 thousand "
            "microamperes for each square centimetre. Eleven open rings. From 70 millivolts on they lie on a dashed straight line that meets "
            "zero at 1 microampere, the exchange current. The first three rings lie to the left of the line. A small triangle shows the slope: "
            "118 millivolts for one factor of ten.")
def tafel(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-1, 4), (0, 420), box=(1.5, 1.3, 12.4, 6.4))
    minor(c, f, -1, 4)
    f.axes("", "", "", "", xticks=(-1, 0, 1, 2, 3, 4), xticklabels=("0.1", "1", "10", "100", "1000", "10{,}000"), yticks=(0, 100, 200, 300, 400),
           over=0.15)
    names(c, f, r"size of the current density $|j|$, µA/cm²", r"$|\eta|$, mV", down=0.85, up=0.2)
    c.segment(f(0, 0), f(3.5, 3.5 * TAFEL), color="accent", dash="dashed", width=1.3)
    invented(c, [f(x, v) for x, v in READINGS])
    c.circle(f(0, 0), 0.11, color="accent", fill="accent", width=0.5, layer=MARK)
    c.path([f(2, 2 * TAFEL), f(3, 2 * TAFEL), f(3, 3 * TAFEL)], width=1.0)
    c.text(f(2.5, 2 * TAFEL), STRUT + "factor of ten", pos="below", gap=2)
    c.text(f(3, 2.5 * TAFEL), STRUT + "118 mV", pos="right", gap=3)
    c.text(f(-0.9, 385), STRUT + "open rings: invented readings", pos="right", gap=0)
    c.arrow(f(-0.35, 95), f(-0.03, 14), color="accent", width=0.8)
    c.text(f(-0.93, 115), STRUT + r"$j_0$, found by going back", pos="right", color="accent", gap=0)
