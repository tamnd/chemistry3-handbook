"""P7, Chapter 4, fig:lay-filling-or-reacting. A layer that fills, and a layer that fills beside a reaction."""

import math

from _p7 import STRUT, page
from _p7_04 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

OHM, FARAD, STEP, STEADY = 10.0, 20e-6, 0.050, 1.0e-3                       # the steady current is invented
DOOR = STEP / STEADY - OHM                                                  # ohm: the reaction as a resistance beside the layer
FAST = 1000 * FARAD * OHM * DOOR / (OHM + DOOR)                             # ms
assert round(DOOR) == 40 and round(FAST, 2) == 0.16


@figure("p7-04-filling-or-reacting", size=(FULL, 2.4), kind="graph",
        alt="Current in milliamperes against time from 0 to 1.2 milliseconds. Both curves begin at 5. The full curve falls to zero. The dashed one "
            "falls to 1 and stays there.")
def two(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 1.2), (0, 5.5), box=(1.3, 1.25, 9.6, 5.1))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), yticks=(0, 1, 2, 3, 4, 5), over=0.15)
    names(c, f, "time after the step, ms", "current, mA")
    f.curve(lambda t: 5 * math.exp(-t / 0.2), 0, 1.2)
    f.curve(lambda t: 1 + 4 * math.exp(-t / FAST), 0, 1.2, color="ink", dash="dashed", width=1.2)
    c.text(f(1.22, 1.0) + (0, 0.42), STRUT + "electrons cross:", pos="right", gap=2)
    c.text(f(1.22, 1.0), STRUT + "it goes on (invented)", pos="right", gap=2)
    c.text(f(1.22, 0.0), STRUT + "only the layer: it ends", color="accent", pos="right", gap=4)
