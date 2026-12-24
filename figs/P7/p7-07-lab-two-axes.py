"""P7, Chapter 7, fig:btv-lab-two-axes. The forecast for the seven groups of resistors on two axes."""

import math

from _p7 import STRUT, page
from _p7_07 import GROUPS, minor, names, strips

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

DOTS = [strips(r) for r in GROUPS]
OHMS = ("5000", "3000", "2000", "1000", "500", "333", "200")
assert [round(i, 3) for i, _ in DOTS] == [0.126, 0.198, 0.282, 0.501, 0.844, 1.106, 1.484]


@figure("p7-07-lab-two-axes", size=(FULL, 2.9), kind="graph",
        alt="Two panels with the same seven computed points, voltage from 629 down to 297 millivolts. Left, against the current from 0 to 1.6 milliamperes: "
            "the curve starts steep and gets flatter. The points have the names of their groups, from 5000 to 200 ohm. Right, against the current "
            "on an axis with powers of ten from 0.1 to 2: the curve gets steeper to the right and falls away from a dashed straight line, which "
            "is what the electrodes would give without the vinegar.")
def axes(c):
    page(c, FULL, 2.9)
    ys = (0, 200, 400, 600)
    f = ph.Frame(c, (0, 1.7), (0, 760), box=(1.2, 1.3, 6.3, 6.2))
    f.axes("", "", "", "", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=ys, over=0.12)
    names(c, f, "current, mA", "voltage, mV", down=0.85, up=0.2)
    xs = [0.03 + 1.6 * k / 200 for k in range(201)]
    ohm = [900 - 120 * math.log10(1000 * x) - 150 * x for x in xs]
    f.curve((xs, ohm), color="accent", width=1.0)
    g = ph.Frame(c, (-1, 0.301), (0, 760), box=(7.9, 1.3, 13.0, 6.2))
    minor(c, g, -1, 0)
    g.axes("", "", "", "", xticks=(-1, math.log10(0.2), math.log10(0.5), 0, math.log10(2)), xticklabels=("0.1", "0.2", "0.5", "1", "2"), yticks=ys, over=0.12)
    names(c, g, "current, mA", "voltage, mV", down=0.85, up=0.2)
    zs = [-1 + k / 100 for k in range(124)]
    g.curve((zs, [900 - 120 * (3 + z) - 150 * 10**z for z in zs]), color="accent", width=1.0)
    c.segment(g(-1, 660), g(0.301, 900 - 120 * 3.301), dash="dashed", width=1.1)
    c.text(g(0.28, 650), STRUT + "without the vinegar", pos="left", gap=0)
    for (i, u), name in zip(DOTS, OHMS, strict=True):
        for p in (f(i, u), g(math.log10(i), u)):
            c.circle(p, 0.08, color="accent", fill="accent", width=0.4, layer=MARK)
        right, up = {"5000": (0.12, 0.42), "3000": (0.22, 0.2), "2000": (0.28, 0.1)}.get(name, (0.15, 0.3))
        x, y = f(i, u)
        c.text((x + right, y + up), STRUT + name + (" ohm" if name == "5000" else ""), pos="right", gap=0)
