"""P7, Chapter 10, fig:duk-lab-five-speeds. Five measured voltammograms of ferrocyanide, and two ways to read their first peak."""

import math

from _p7 import STRUT, page
from _p7_10 import IRON, draw, iron, iron_peaks, measured, names, split, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RAW = [(float(v), p[1] / math.sqrt(float(v) / 1000)) for v, p in iron_peaks().items()]
NET = [(float(v), (p[1] - p[4]) / math.sqrt(float(v) / 1000)) for v, p in iron_peaks().items()]
assert [round(y) for _, y in RAW] in ([294, 332, 360, 379, 392], [294, 332, 361, 379, 392]) and [round(y) for _, y in NET] == [282, 276, 272, 275, 278]
WARM = "#B45309"


@figure("p7-10-lab-five-speeds", size=(FULL, 3.4), kind="graph",
        alt="Left: five measured curves, the current in microamperes against the potential from 0 to 0.8 volt; the first peaks near 0.3 volt climb from 42 to 152, the second ones near 0.21 volt go down from minus 34 to minus 129, and "
            "above 0.5 volt all currents climb again. Right: the peak over the root of the speed. The upper dots, from zero, climb from 294 to 392; the lower ones stay between 272 and 282.")
def five(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 0.85), (-150, 200), box=(1.35, 1.25, 6.7, 7.1))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(-100, 0, 100, 200), over=0.12)
    names(c, f, "potential, V", "current, µA", down=0.85, up=0.2)
    zero(c, f)
    for v in IRON:
        there, _ = split(iron(v))
        draw(c, f, iron(v), len(there) - 1, width=1.6, heads=(0.22, 0.45) if v == IRON[-1] else (0, 0))
    g = ph.Frame(c, (0, 170), (0, 450), box=(8.2, 1.25, 12.8, 7.1))
    g.axes("", "", "", "", xticks=(0, 50, 100, 150), yticks=(0, 100, 200, 300, 400), over=0.12)
    names(c, g, "scan speed, mV/s", "peak / root of the speed", down=0.85, up=0.2)
    measured(c, [g(*p) for p in RAW], colour=WARM, r=0.1)
    measured(c, [g(*p) for p in NET], colour="accent", r=0.1)
    c.text(g(75, 390), STRUT + "from zero", pos="center", color=WARM)
    c.text(g(88, 225), STRUT + "from the current", pos="center", color="accent")
    c.text(g(88, 192), STRUT + "before the peak", pos="center", color="accent")
