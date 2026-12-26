"""P7, Chapter 9, fig:way-small-disc-stands-still. The current density of a large and of a tiny disc after a step, on logarithmic axes."""

import math

from _p7 import STRUT, page
from _p7_09 import D, F, current, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def density(t, r):
    """In mA/cm^2: the root of the time and the steady part of a disc with the radius r in metres."""
    return current(t) + 0.1 * F * D / (math.pi * r / 4)


assert round(0.1 * F * D / (math.pi * 5e-6 / 4), 2) == 1.72 and round(1e6 * math.pi * 5e-6 / 4, 1) == 3.9
assert density(100, 5e-4) / current(100) < 2.3 and density(1, 5e-6) / density(100, 5e-6) < 1.1


@figure("p7-09-small-disc-stands-still", size=(FULL, 3.1), kind="graph",
        alt="The current density against the time from 0.001 to 1000 seconds, both axes with powers of ten. The large disc follows a dashed falling line for about a second and is at 0.02 milliamperes for each "
            "square centimetre at the end. The tiny disc leaves the line near a hundredth of a second and stays at 1.7.")
def small(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-3, 3), (-3, 1), box=(1.7, 1.25, 9.9, 6.7))
    f.axes("", "", "", "", xticks=range(-3, 4), xticklabels=("0.001", "0.01", "0.1", "1", "10", "100", "1000"), yticks=range(-3, 2), yticklabels=("0.001", "0.01", "0.1", "1", "10"), over=0.12)
    names(c, f, "time, s", r"current density, mA/cm$^2$", down=0.85, up=0.2)
    xs = [-3 + 0.03 * k for k in range(201)]
    lg = math.log10
    f.curve((xs, [lg(current(10**x)) for x in xs]), color="ink", width=1.2, dash="dashed")
    f.curve((xs, [lg(density(10**x, 5e-6)) for x in xs]), color="accent", width=2.7)
    f.curve((xs, [lg(density(10**x, 5e-4)) for x in xs]), color="accent", width=1.8)
    for r, a, b in ((5e-6, "tiny disc,", "5 µm"), (5e-4, "large disc,", "0.5 mm")):
        y = f(0, lg(density(1000, r)))[1]
        c.text((10.15, y + 0.2), STRUT + a, pos="right", gap=0)
        c.text((10.15, y - 0.25), STRUT + b, pos="right", gap=0)
    c.text((10.15, f(0, lg(current(1000)))[1] - 0.35), STRUT + "only the root", pos="right", gap=0, color="mutedtext")
