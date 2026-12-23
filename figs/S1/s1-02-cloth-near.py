"""S1, Chapter 2, fig:mat-cloth-near. A shirt, and its threads in a hand lens."""

import numpy as np
from _s1 import INK, MATERIALS, Art, lens, oval, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


def weave(a, r, w=0.62):
    """Threads that go over and under each other, in the circle of radius r round the middle of a."""
    def cut(pts):
        d = np.hypot(*np.asarray(pts, float).T)
        return np.asarray(pts, float) * np.minimum(1, r / np.maximum(d, 1e-9))[:, None]

    line, n = MATERIALS["cloth"][1], int(r / w) + 1
    a.shape(oval((0, 0), r, r, n=80), "#6E5BB0", None)
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y, over = i * w, j * w, (i + j) % 2 == 0
            if np.hypot(x, y) > r + 0.55 * w:
                continue
            u, v = (0.62 * w, 0.4 * w) if over else (0.4 * w, 0.62 * w)
            a.shape(cut([(x + p * u, y + q * v) for p, q in ((-1, -1), (-0.5, -1.06), (0.5, -1.06), (1, -1), (1.05, 0), (1, 1), (0.5, 1.06), (-0.5, 1.06), (-1, 1), (-1.05, 0))]),
                    "#C3B4EC" if over else "#A894DC", line, 0.9)


@figure("s1-02-cloth-near", size=(FULL, 2.3), kind="drawing",
        alt="On the left a violet shirt with a small ring on it. Two dashed lines go to a large hand lens on the right. In the lens are thick threads: each one goes over the "
            "next thread, then under the one after it.")
def cloth_near(c):
    page(c, FULL, 2.3)
    thing(Art(c, (3.3, 0.2), 2.35), "shirt", "cloth")
    p, r, q, big = np.array((3.5, 3.0)), 0.45, np.array((8.9, 3.05)), 2.35
    a = Art(c)
    for s in (1, -1):
        u, v = p + (0.05, s * r), q + (-0.9, s * 2.17)
        n = 14
        for k in range(n):
            a.stroke([u + (v - u) * k / n, u + (v - u) * (k + 0.55) / n], INK, 1.3, soft=False)
    c.circle(p, r, color=INK, width=2.2)
    weave(Art(c, q), big)
    lens(c, q, big, handle=-28)
