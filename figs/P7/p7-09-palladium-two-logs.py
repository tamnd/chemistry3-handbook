"""P7, Chapter 9, fig:way-palladium-two-logs. The measured current of a palladium foil after a step, on logarithmic axes."""

import math

from _p7 import STRUT, page
from _p7_09 import MARK, foil, names, nearest, powers, square

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

OUT, IN = foil(55, 2), foil(55, 1)
ROOT = 8.1                                        # mA times the root of a second, the flat part of the way out
assert [round(nearest(OUT, t)[1], 2) for t in (1, 5, 10, 100)] == [7.39, 3.54, 2.57, 0.35]


def thin(series, last):
    """At most ten points for each factor of ten in the time."""
    out = []
    for t, i in series:
        if t <= last and i > 0 and (not out or math.log10(t / out[-1][0]) > 0.095):
            out.append((t, i))
    return out


@figure("p7-09-palladium-two-logs", size=(FULL, 3.4), kind="graph",
        alt="The current in milliamperes against the time from 0.2 to 500 seconds, both axes with powers of ten. The dots, hydrogen going out, start near 12, follow a dashed line of slope minus one half from 2 to 20 "
            "seconds and then fall steeply to 0.02. The squares, hydrogen going in, start at 2.6 and fall in a flat bow to 0.2; only at the end they have the slope of a second dashed line.")
def two_logs(c):
    page(c, FULL, 3.4)
    lg = math.log10
    f = ph.Frame(c, (-1, 3), (-2, 1.3), box=(1.6, 1.25, 10.3, 7.6))
    f.axes("", "", "", "", xticks=(-1, 0, 1, 2, 3), xticklabels=("0.1", "1", "10", "100", "1000"), yticks=(-2, -1, 0, 1), yticklabels=("0.01", "0.1", "1", "10"), over=0.12)
    powers(f, x=(-1, 0, 1, 2), y=(-2, -1, 0, 1))
    names(c, f, "time, s", "current, mA", down=0.85, up=0.2)
    c.segment(f(-0.6, lg(ROOT) + 0.3), f(2.6, lg(ROOT) - 1.3), color="accent", width=1.4, dash="dashed")
    c.segment(f(1.1, lg(0.214) + (lg(500) - 1.1) / 2), f(2.95, lg(0.214) + (lg(500) - 2.95) / 2), color="accent", width=1.4, dash="dashed")
    for t, i in thin(OUT, 500):
        if i >= 0.01:
            c.circle(f(lg(t), lg(i)), 0.075, color="ink", width=0.5, fill="ink", layer=MARK)
    for t, i in thin(IN, 505):
        square(c, *f(lg(t), lg(i)), r=0.07)
    c.circle((10.7, 6.6), 0.075, color="ink", width=0.5, fill="ink", layer=MARK)
    c.text((10.95, 6.6), STRUT + "H goes out", pos="right", gap=0)
    square(c, 10.7, 5.9, r=0.07)
    c.text((10.95, 5.9), STRUT + "H goes in", pos="right", gap=0)
    c.segment((10.5, 5.2), (10.9, 5.2), color="accent", width=1.4, dash="dashed")
    c.text((10.95, 5.2), STRUT + "slope −0.5", pos="right", gap=0)
