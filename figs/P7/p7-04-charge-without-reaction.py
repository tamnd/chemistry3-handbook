"""P7, Chapter 4, fig:lay-charge-without-reaction. A step of 50 mV: the cell, the border, the current."""

import math

from _p7 import STRUT, liquid, meter, page, vessel
from _p7_04 import metal, names, plus, wet_ion

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEP, OHM, FARAD = 0.050, 10.0, 20e-6
TAU = 1000 * OHM * FARAD                                                    # ms
assert round(TAU, 3) == 0.2 and round(1000 * STEP / OHM, 3) == 5.0 and round(5 * math.exp(-1 / TAU), 2) == 0.03


@figure("p7-04-charge-without-reaction", size=(FULL, 2.4), kind="three-views",
        alt="Left: a glass with salt water, a small plate and a large plate, joined by a wire with an ammeter. Middle: a block of metal with four "
            "plus signs at its skin and four minus ions in front of it. Right: the current against the time. It jumps to 5 milliamperes and "
            "fades to nearly zero within one millisecond.")
def three(c):
    page(c, FULL, 2.4)
    liquid(c, 0.4, 1.2, 3.7, 3.3)
    metal(c, 0.95, 1.6, 1.12, 4.1)
    metal(c, 2.6, 1.35, 3.25, 4.1)
    vessel(c, 0.4, 1.2, 3.7, 3.9)
    ph.wire(c, [(1.03, 4.1), (1.03, 5.1), (2.92, 5.1), (2.92, 4.1)])
    meter(c, 1.98, 5.1, 0.34, "A")
    c.text((2.05, 0.4), STRUT + "you see")
    metal(c, 5.0, 1.2, 6.0, 5.3)
    for k in range(4):
        y = 1.75 + 1.0 * k
        plus(c, 5.82, y)
        wet_ion(c, 6.38, y, -1)
    wet_ion(c, 7.5, 2.4, 1)
    wet_ion(c, 7.75, 3.55, -1)
    wet_ion(c, 7.4, 4.6, 1)
    c.text((6.5, 0.4), STRUT + "the border")
    f = ph.Frame(c, (0, 1.0), (0, 5.5), box=(9.6, 1.45, 12.9, 4.85))
    f.axes("", "", "", "", xticks=(0, 0.5, 1), yticks=(0, 1, 2, 3, 4, 5), over=0.15)
    names(c, f, "", "current, mA", up=0.2)
    f.curve(lambda t: 1000 * STEP / OHM * math.exp(-t / TAU), 0, 1.0)
    c.text((11.25, 0.4), STRUT + "time, ms")
