"""A1, Chapter 10, fig:bee-slices. Two, four and eight slices that each let 80 percent through. The web edition moves it."""

import math

from _a1_10 import ANALYTE, STRUT, TEA, W, beam, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
SHARE = 0.8
ROWS = ((2, "64", "0.194"), (4, "41", "0.388"), (8, "16.8", "0.775"))
for n, light, a in ROWS:
    left = 100 * SHARE ** n
    assert (f"{left:.1f}" if n == 8 else f"{left:.0f}") == light and f"{-math.log10(SHARE ** n):.3f}" == a
X0, STEP, LAST, BAR = 1.75, 0.62, 7.5, 4.3


@figure("a1-10-slices-slider", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three rows. Light goes through two, four and eight equal slices. Behind them 64, 41 and 16.8 percent of it are left, and the bars of the "
            "absorbance are 0.194, 0.388 and 0.775 long.")
def slices(c):
    page(c, FULL, 2.75)
    c.text((8.05, 6.45), STRUT + "light, percent", color="mutedtext")
    c.text((9.35, 6.45), STRUT + "absorbance", pos="right", color="mutedtext")
    for (n, light, a), y in zip(ROWS, (5.2, 3.15, 1.1), strict=True):
        c.text((0.05, y), STRUT + f"{n} slices", pos="right")
        beam(c, X0 - 0.45, X0, y, 1.5)
        for k in range(n):
            x = X0 + k * STEP
            beam(c, x, LAST - 0.1 if k == n - 1 else x + STEP, y, 1.5 * SHARE ** (k + 1))
            c.polygon([(x - 0.1, y - 0.85), (x + 0.1, y - 0.85), (x + 0.1, y + 0.85), (x - 0.1, y + 0.85)], fill=seen(TEA, 14), color="#5B6472", width=0.7)
        c.text((8.05, y), STRUT + light)
        c.polygon([(9.4, y - 0.18), (9.4 + 4.0 * float(a), y - 0.18), (9.4 + 4.0 * float(a), y + 0.18), (9.4, y + 0.18)], fill=ANALYTE, color=None)
        c.text((9.35, y + 0.55), STRUT + a, pos="right", color=ANALYTE)
