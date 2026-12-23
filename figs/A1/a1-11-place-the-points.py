"""A1, Chapter 11, fig:cal-place. A wide and a narrow plan with six glasses, and a sample at 8 mg/L read back on each."""

import numpy as np
from _a1_11 import ANALYTE, B, STRUT, TITRANT, W, back, band, dots, page, plot

from chb.figlib import FULL, figure

BIG = 0.012                                                  # ten times the scatter of the example
PLANS = ((0, 10), (4, 6))
WANT = 8.0


def spread(lo, hi):
    x = np.linspace(lo, hi, 6)
    return x, x.mean(), ((x - x.mean()) ** 2).sum()


U = [back(WANT, 1, 6, m, s, BIG, B) for _, m, s in (spread(*p) for p in PLANS)]
assert [round(u, 2) for u in U] == [0.27, 0.50]


@figure("a1-11-place-the-points", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two plots with a line and a blue strip around it. On the left six points go from 0 to 10, the strip keeps nearly one width, and a sample at 8 has a bar of 0.27 to each side. On the "
            "right six points stand close together from 4 to 6, the strip opens like a trumpet, and the bar at 8 is 0.50.")
def place(c):
    page(c, FULL, 2.7)
    for k, (lo, hi) in enumerate(PLANS):
        x0 = 1.15 + k * W / 2
        x, m, s = spread(lo, hi)
        f = plot(c, (x0, 1.45, x0 + 5.2, 5.75), (0, 10.4), (-0.02, 0.56), range(0, 11, 2), (0, 0.2, 0.4), "mg/L", "signal")
        c.text((x0 + 2.7, 6.45), STRUT + ("the glasses go from 0 to 10" if k == 0 else "the glasses go from 4 to 6"))
        band(f, lambda t: B * t, lambda t, m=m, s=s: B * back(t, 1, 6, m, s, BIG, B), 0, 10.4, ANALYTE)
        f.curve(lambda t: B * t, 0, 10.4, color="ink", width=1.1)
        dots(f, x, B * x)
        y = B * WANT
        c.path([tuple(f(0, y)), tuple(f(WANT, y)), tuple(f(WANT, -0.02))], color=TITRANT, width=1.2, dash="dashed")
        a, b = f(WANT - U[k], -0.02), f(WANT + U[k], -0.02)
        c.segment((a[0], a[1] + 0.07), (b[0], b[1] + 0.07), color=TITRANT, width=5)
        c.text((x0 + 3.95, 0.15), STRUT + rf"$8.0 \pm {U[k]:.2f}$ mg/L", color=TITRANT)
