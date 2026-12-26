"""P7, Chapter 4, fig:lay-the-dip. The capacitance of the cloud against the voltage of the wall."""

import math

from _p7 import STRUT, page
from _p7_04 import cloud, names
from _p7_numbers import heat

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(math.cosh(0.1 / (2 * heat())), 1) == 3.6
TOP = 150.0
LINES = ((0.1, "solid", "0.1 mol/L"), (0.01, "dashed", "0.01"), (0.001, "dash dot", "0.001"))


@figure("p7-04-the-dip", size=(FULL, 2.8), kind="graph",
        alt="The capacitance of the cloud against the voltage from -150 to 150 millivolts. Three valleys with their bottoms at zero volts. The bottoms are "
            "at 72, 23 and 7 microfarads for each square centimetre for 0.1, 0.01 and 0.001 moles in a litre.")
def dip(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (-0.15, 0.15), (0, TOP), box=(1.5, 1.25, 11.3, 6.2))
    f.axes("", "", "", "", xticks=(-0.1, -0.05, 0, 0.05, 0.1), xticklabels=["-100", "-50", "0", "50", "100"], yticks=(0, 50, 100, 150), over=0.15)
    names(c, f, "voltage of the wall, mV", "cloud, µF/cm²")
    for k, (conc, dash, words) in enumerate(LINES):
        xs = [-0.15 + 0.001 * j for j in range(301)]
        xs = [x for x in xs if cloud(conc, x) <= TOP]
        f.curve((xs, [cloud(conc, x) for x in xs]), dash=dash, color="accent" if k == 0 else "ink", width=1.6 if k == 0 else 1.2)
        at, pos = ((0, "above"), (0.075, "below right"), (0.1, "below right"))[k]
        c.text(f(at, cloud(conc, at)), STRUT + words, pos=pos, gap=2, color="accent" if k == 0 else "ink")
