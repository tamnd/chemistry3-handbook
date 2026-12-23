"""A1, Chapter 9, fig:grv-surface-share. The share of the ions of a cube of silver chloride that lie at its surface."""

import math

from _a1_09 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.75
STEP = 0.5549 / 2                        # nanometres from an ion to its neighbour in silver chloride


def share(nm):
    n = nm / STEP
    return 1 - (1 - 2 / n) ** 3


POINTS = ((10, "10 nm: 16 percent"), (100, "100 nm: 1.7 percent"), (1000, "1 µm: 0.17 percent"), (10000, "10 µm: 0.017 percent"))
assert [round(100 * share(x), k) for (x, _), k in zip(POINTS, (0, 1, 2, 3), strict=True)] == [16, 1.7, 0.17, 0.017]


@figure("a1-09-surface-of-small-grains", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line that falls from the upper left to the lower right, both axes in steps of ten. The share of the ions at the surface is " + "; ".join(t for _, t in POINTS) + ".")
def surface(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0.7, 4.3), (-3.0, 2.0), box=(1.7, 1.1, 12.9, 6.0))
    f.axes("", "", "", "", xticks=(1, 2, 3, 4), xticklabels=tuple("\\text{%s}" % t for t in ("10 nm", "100 nm", "1 µm", "10 µm")), yticks=(-3, -2, -1, 0, 1, 2), yticklabels=("0.001", "0.01", "0.1", "1", "10", "100"), grid=True)
    c.text((1.8, 6.45), STRUT + "ions at the surface, percent", pos="right", color="mutedtext")
    c.text((7.3, 0.3), STRUT + "edge of the cube", color="mutedtext")
    f.curve(lambda u: math.log10(100 * share(10 ** u)), 0.75, 4.25, color=ANALYTE, width=1.8)
    for x, t in POINTS:
        p = f(math.log10(x), math.log10(100 * share(x)))
        c.circle(p, 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
        c.text((p[0] + 0.2, p[1] + 0.32) if x < 5000 else (p[0] - 0.25, p[1] - 0.3), STRUT + t, pos="right" if x < 5000 else "left")
