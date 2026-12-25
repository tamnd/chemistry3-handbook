"""P7, Chapter 10, fig:duk-where-28-comes-from. Where the peak is, and how much of the partner at the metal has reacted there."""

import math

from _p7 import STRUT, page
from _p7_10 import duck, names, spot

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()


@figure("p7-10-where-28-comes-from", size=(FULL, 3.6), kind="graph",
        alt="Two graphs above each other with the same axis of the potential from minus 150 to 150 millivolts. Above: the part of the partner at the metal that has reacted, a step from 0 to 1; it is one half at zero and three "
            "quarters at 28.5 millivolts. Below: the current density with its peak of 225 microamperes for each square centimetre at 28.5 millivolts. Two dashed lines go through both graphs.")
def where(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (-150, 150), (0, 1.05), box=(1.6, 5.3, 12.4, 8.0))
    f.axes("", "", "", "", xticks=(-150, -100, -50, 0, 50, 100, 150), xticklabels=[""] * 7, yticks=(0, 0.5, 1), over=0.1)
    names(c, f, "", "part that has reacted at the metal", up=0.15)
    xs = [2 * k - 150 for k in range(151)]
    f.curve((xs, [1 / (1 + math.exp(-x / 25.693)) for x in xs]), color="ink", width=2.0)
    g = ph.Frame(c, (-150, 150), (0, 250), box=(1.6, 1.25, 12.4, 4.2))
    g.axes("", "", "", "", xticks=(-150, -100, -50, 0, 50, 100, 150), yticks=(0, 100, 200), over=0.1)
    names(c, g, "potential past the middle, mV", r"current density, µA/cm$^2$", down=0.85, up=0.12)
    part = [p for p in CURVE[:N] if -150 <= p[0] <= 150]
    g.curve(([p[0] for p in part], [1000 * p[1] for p in part]), color="accent", width=2.3)
    for x in (0, 28.5):
        c.segment(g(x, 0), g(x, 225 if x else 191), color="muted", width=0.9, dash="dashed")
        c.segment(f(x, 0), f(x, 0.75 if x else 0.5), color="muted", width=0.9, dash="dashed")
    spot(c, f, 0, 0.5, "one half", "left")
    spot(c, f, 28.5, 0.752, "three quarters", 315)
    spot(c, g, 28.5, 224.7, "28.5 mV", 45, 4)
