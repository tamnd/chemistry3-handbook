"""F2, Chapter 8, fig:dis-check-first-drops. A curve for a check: three beakers under one still. A sketch, not a measurement."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

CUTS = (0, 6, 38, 46)


def t(v):
    """A first part that boils low, a flat part at 77 degrees, and a rest that boils higher."""
    return 77.0 - 17.0 * math.exp(-v / 1.8) + 26.0 / (1 + math.exp(-(v - 41.5) / 1.1))


assert abs(t(7) - 77) < 0.5 and abs(t(37) - 77) < 0.6


@figure("f2-08-check-first-drops", size=(WIDE, 2.4), kind="graph",
        alt="A curve of the temperature at the arm against the volume collected. It rises from 60 to 77 degrees over the first 6 millilitres, stays at 77 degrees up to 38 millilitres "
            "and rises to 103 degrees up to 46 millilitres. The three parts have the names A, B and C.")
def first_drops(c):
    f = ph.Frame(c, (0, 50), (55, 108), box=(0, 0, 8.4, 4.2))
    f.axes("", "", "mL", "", xticks=(0, 10, 20, 30, 40), yticks=(60, 70, 80, 90, 100), xticklabels=("0", "10", "20", "30", "40"), yticklabels=("60", "70", "80", "90", "100"))
    c.text(f(0, 108) + (0.2, 0.3), "temperature at the arm, °C", pos="right")
    c.text(f(50, 55) + (0, -0.75), "volume collected, mL", pos="left")
    for v in CUTS[1:]:
        c.helper(f(v, 55), f(v, 104))
    for name, x, y in zip("ABC", CUTS, CUTS[1:], strict=False):
        c.text(f((x + y) / 2 - (2.4 if name == "C" else 0), 97), name, gap=0)
    c.curve([f(v / 4, t(v / 4)) for v in range(0, 185)], color="series1", width=1.5)
