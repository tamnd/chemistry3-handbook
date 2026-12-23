"""A1, Chapter 11, fig:cal-same-r2. Four sets with the same best line, scatter and r squared."""

import numpy as np
from _a1_11 import STRUT, best, dots, page, plot, rests
from _a1_11_shapes import arch, clean, cloud, funnel

from chb.figlib import FULL, figure

X = np.arange(1, 9.0)
SIZE = 0.05 * np.sqrt(((X - 4.5) ** 2).sum() * (1 / 0.99 - 1) / 6)
ONE = np.array([0, 0, 0, 0, 0, 1, 0, 0.0])
SETS = [clean(X, d, SIZE) for d in (cloud(4, 8), arch(X, 1, 0), ONE, funnel(X, 2) * (X / 8))]
for _d in SETS:
    _a, _b, _s, _r, _ = best(X, 0.02 + 0.05 * X + _d)
    assert (round(_a, 9), round(_b, 9), round(_s, 9), round(_r, 9)) == (0.02, 0.05, round(SIZE, 9), 0.99)


@figure("a1-11-same-r2-four-sets", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Four small calibrations A, B, C and D with eight points and the same line. Below each stands what is left. A: jumps without order. B: an arch. C: one point stands far above, and the others lie "
            "on a slope a little below. D: small on the left and larger and larger on the right.")
def four(c):
    page(c, FULL, 2.85)
    for k, d in enumerate(SETS):
        x0 = 0.3 + 3.35 * k
        f = plot(c, (x0, 3.7, x0 + 2.95, 6.25), (0, 8.8), (0, 0.52), (), ())
        f.curve(lambda t: 0.02 + 0.05 * t, 0.2, 8.7, color="ink", width=1.1)
        dots(f, X, 0.02 + 0.05 * X + d, r=0.075)
        c.text((x0 + 0.35, 5.9), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        g = plot(c, (x0, 0.9, x0 + 2.95, 2.95), (0, 8.8), (-0.032, 0.032), (), ())
        rests(g, X, d)
    c.text((0.3, 3.3), STRUT + "what is left:", pos="right", color="mutedtext")
    c.text((6.73, 0.4), STRUT + "concentration", color="mutedtext")
    c.text((6.73, 6.85), "$r^2 = 0.990$ \\ in all four")
