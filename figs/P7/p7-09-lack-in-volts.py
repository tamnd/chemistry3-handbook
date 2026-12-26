"""P7, Chapter 9, fig:way-lack-in-volts. The voltage that a lack of the partner costs, against the part of the limiting current."""

import math

from _p7 import STRUT, page
from _p7_09 import heat, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def cost(part):
    """In mV, for one electron at 25 degrees Celsius."""
    return 1000 * heat() * math.log(1 - part)


assert [round(cost(p), 1) for p in (0.5, 0.9, 0.99)] == [-17.8, -59.2, -118.3]


@figure("p7-09-lack-in-volts", size=(FULL, 3.0), kind="graph",
        alt="The voltage in millivolts against the part of the limiting current from 0 to 1. The curve starts at zero and falls slowly: minus 18 at one half, minus 59 at 0.9. Then it dives down beside the "
            "line at 1: minus 118 at 0.99.")
def lack(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 1.05), (-140, 0), box=(1.6, 1.25, 9.9, 6.4))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-120, -80, -40, 0), over=0.12)
    names(c, f, "part of the limiting current", "voltage of the lack, mV", down=0.85, up=0.2)
    us = [140 * k / 200 for k in range(201)]
    f.curve(([1 - math.exp(-u / (1000 * heat())) for u in us], [-u for u in us]), color="accent", width=2.4)
    c.segment(f(1, -140), f(1, 0), color="ink", width=1.0, dash="dashed")
    for p, at in ((0.5, -140), (0.9, -145), (0.99, "right")):
        f.point(p, cost(p))
        c.text(f(p, cost(p)), f"${cost(p):.0f}$", pos=at, gap=6)
    for y, words in ((5.3, "dashed line:"), (4.85, "the limit"), (3.9, "No voltage"), (3.45, "reaches it.")):
        c.text((10.4, y), STRUT + words, pos="right", gap=0, color="mutedtext")
