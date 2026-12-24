"""P7, Chapter 7, fig:btv-lab-two-axes. The forecast for the seven groups of resistors on two axes."""

import math

from _p7 import STRUT, page
from _p7_07 import GROUPS, minor, names, strips

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

DOTS = [strips(r) for r in GROUPS]
OHMS = ("500", "300", "200", "100", "50", "33", "20")
assert [round(i, 3) for i, _ in DOTS] == [1.017, 1.566, 2.172, 3.636, 5.625, 6.933, 8.562]


@figure("p7-07-lab-two-axes", size=(FULL, 2.9), kind="graph",
        alt="Two panels with the same seven computed points, voltage from 509 down to 171 millivolts. Left, against the current from 0 to 10 milliamperes: "
            "the curve starts steep and gets flatter. The points have the names of their groups, from 500 to 20 ohm. Right, against the current "
            "on an axis with powers of ten from 1 to 10: the curve gets steeper to the right and falls away from a dashed straight line, which "
            "is what the electrodes would give without the vinegar.")
def axes(c):
    page(c, FULL, 2.9)
    ys = (0, 200, 400, 600)
    f = ph.Frame(c, (0, 10), (0, 640), box=(1.2, 1.3, 6.3, 6.2))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=ys, over=0.12)
    names(c, f, "current, mA", "voltage, mV", down=0.85, up=0.2)
    xs = [0.12 + 9.2 * k / 200 for k in range(201)]
    ohm = [900 - 120 * math.log10(1000 * x) - 30 * x for x in xs]
    f.curve((xs, ohm), color="accent", width=1.0)
    g = ph.Frame(c, (0, 1), (0, 640), box=(7.9, 1.3, 13.0, 6.2))
    minor(c, g, 0, 1)
    g.axes("", "", "", "", xticks=(0, math.log10(2), math.log10(5), 1), xticklabels=("1", "2", "5", "10"), yticks=ys, over=0.12)
    names(c, g, "current, mA", "voltage, mV", down=0.85, up=0.2)
    zs = [k / 100 for k in range(98)]
    g.curve((zs, [900 - 120 * (3 + z) - 30 * 10**z for z in zs]), color="accent", width=1.0)
    c.segment(g(0, 540), g(1, 420), dash="dashed", width=1.1)
    c.text(g(0.98, 565), STRUT + "without the vinegar", pos="left", gap=0)
    for (i, u), name in zip(DOTS, OHMS, strict=True):
        for p in (f(i, u), g(math.log10(i), u)):
            c.circle(p, 0.08, color="accent", fill="accent", width=0.4, layer=MARK)
        c.text(f(i, u), STRUT + name + (" ohm" if name == "500" else ""), pos="below left" if name == "300" else "above right", gap=2)
