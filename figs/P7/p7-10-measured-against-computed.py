"""P7, Chapter 10, fig:duk-measured-against-computed. The cobalt curve at 0.20 V/s, and two computed ones."""

import math

from _p7 import STRUT, page
from _p7_10 import DISC, MIDDLE, RT_F, cobalt, key, measured, names, scan, unit, volts, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

D, V, K = 4.4e-10, 0.2, 2.0e-4                      # m^2/s of the example, V/s, and the rate that we chose, m/s


def model(slow=None):
    """(V, µA) of a couple that takes an electron first: both axes of the general curve change their sign."""
    curve, _ = scan(-12.0, 11.25, d=0.05, slow=slow)
    u = 1000 * DISC * unit(V, d=D)
    return [(MIDDLE - volts(x) / 1000, -u * y) for x, y in curve]


FAST, SLOW = model(), model(K / math.sqrt(D * V / RT_F))
assert abs(min(p[1] for p in FAST) + 17.8) < 0.1


@figure("p7-10-measured-against-computed", size=(FULL, 3.5), kind="graph",
        alt="The current in microamperes against the potential. Dots: the measured curve at 0.2 volt in a second, with a first peak of minus 17.8 at minus 1.312 volt. The dashed computed curve has its peaks a little too near to "
            "each other. The solid one goes nearly through the dots at both peaks. On the way there, before the peak and after it, the dots lie a little lower than both lines.")
def compare(c):
    page(c, FULL, 3.5)
    f = ph.Frame(c, (-1.6, -0.95), (-20, 15), box=(1.5, 1.25, 12.6, 7.8))
    f.axes("", "", "", "", xticks=(-1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1), yticks=(-20, -10, 0, 10), over=0.12)
    names(c, f, "potential against ferrocene, V", "current, µA", down=0.85, up=0.2)
    zero(c, f)
    f.curve(tuple(zip(*SLOW, strict=True)), color="accent", width=2.2)
    f.curve(tuple(zip(*FAST, strict=True)), color="ink", width=1.4, dash="dashed")
    measured(c, [f(*p) for p in cobalt("0.2")[::8]], r=0.07)
    c.circle(f(-1.17, -9.5), 0.07, color="ink", width=0.5, fill="ink")
    x, y = f(-1.185, -9.5)
    c.text((x + 0.8, y), STRUT + "measured", pos="right", gap=0)
    x, y = f(-1.185, -12)
    key(c, x, y, "computed, fast", colour="ink", width=1.4, dash="dashed")
    x, y = f(-1.185, -14.5)
    key(c, x, y, "computed, not so fast")
