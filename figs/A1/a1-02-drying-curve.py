"""A1, Chapter 2, fig:sep-drying-curve. The mass of a portion of a leaf against the time in the oven, until two weighings agree."""

import math

from _a1_02 import ANALYTE, STRUT, TITRANT, go, lines, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.7
START, DRY, TAU = 2.000, 0.360, 1.05


def mass(t):
    return DRY + (START - DRY) * math.exp(-t / TAU)


TIMES = (0, 1, 2, 3, 4, 5, 6, 7.5, 9)
MS = [round(mass(t), 3) for t in TIMES]
assert round(1 - DRY / START, 2) == 0.82
assert 0 <= MS[-2] - MS[-1] < 0.002 < MS[-3] - MS[-2]


@figure("a1-02-drying-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt=f"A falling curve of the mass against the hours in an oven. It starts at 2.000 grams and gets flat at 0.360 grams. Nine weighings lie on it. The last two, {MS[-2]:.3f} "
            f"and {MS[-1]:.3f} grams, are marked: they agree within 2 milligrams.")
def curve(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 10), (0, 2.1), box=(1.4, 1.05, 12.6, 6.1))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1.0, 1.5, 2.0), yticklabels=("0", "0.5", "1.0", "1.5", "2.0"), grid=True)
    c.text((1.6, 6.5), STRUT + "mass, g", pos="right", color="mutedtext")
    c.text((7.0, 0.25), STRUT + "hours in the oven", color="mutedtext")
    f.curve(mass, 0, 9.6, color=ANALYTE, width=1.8)
    for t, m in zip(TIMES, MS, strict=True):
        c.circle(f(t, m), 0.11, n=24, fill=ANALYTE if t < 7 else TITRANT, color="white", width=0.8)
    a, b = f(7.5, MS[-2]), f(9, MS[-1])
    c.brace((a[0] - 0.1, a[1] + 0.25), (b[0] + 0.1, b[1] + 0.25), color=TITRANT)
    lines(c, (a[0] + b[0]) / 2, a[1] + 1.15, ("constant mass:", f"{MS[-2]:.3f} g and {MS[-1]:.3f} g"), color=TITRANT)
    p = f(3.6, 0.36)
    go(c, (p[0], f(0, 2.0)[1]), (p[0], p[1] + 0.4), color="muted", width=1.2)
    c.segment(f(0, 2.0), f(3.9, 2.0), color="muted", width=0.8, dash="dashed")
    lines(c, p[0] + 0.2, f(0, 1.5)[1], ("1.640 g have left,", "82 \\% of the leaf"), pos="right")
    assert round(START - DRY, 3) == 1.640
