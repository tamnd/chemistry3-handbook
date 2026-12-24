"""F7, Chapter 13, fig:wlp-motif. One motif on three lattices, and three motifs on one lattice."""

from _f7_13 import CELL, FLAG, TURN, page, tint

import numpy as np

from chb.figlib import FULL, figure

LEAF = [(0.0, 0.0), (0.3, 0.02), (0.62, 0.2), (0.85, 0.62), (0.45, 0.58), (0.12, 0.32)]


@figure("f7-13-motif-or-lattice", size=(FULL, 2.95), kind="drawing",
        alt="Six frames. In the upper row the same flag stands on an oblique, a square and a hexagonal set of points. In the lower row a flag, a leaf and a pair of discs stand on one and the same set of points.")
def f(c):
    page(c, FULL, 2.95)
    for k in range(6):
        x, y = 0.15 + 4.48 * (k % 3), 4.15 - 3.6 * (k // 3)
        box, a = (x, y, x + 4.2, y + 2.95), 1.05
        B = a * np.array(CELL[("oblique", "square", "hexagonal")[k] if k < 3 else "rectangular"]).T * (1.0 if k < 3 else 0.92)
        o = (x + 0.3, y + 0.3)
        shape = LEAF if k == 4 else FLAG
        for i in range(-4, 6):
            for j in range(-1, 5):
                s = np.array(o) + B @ np.array([i, j])
                if k == 5:
                    pair = [(0.0, 0.0, 0.13), (0.34, 0.24, 0.19)]
                    if all(x + r < s[0] + u < box[2] - r and y + r < s[1] + v < box[3] - r for u, v, r in pair):
                        for u, v, r in pair:
                            c.circle((s[0] + u, s[1] + v), r, color=TURN, fill=tint(TURN, 0.5), width=0.7)
                        c.circle(tuple(s), 0.055, color=None, fill="ink")
                    continue
                pts = [tuple(s + 0.55 * np.array(p)) for p in shape]
                if all(x < u < box[2] and y < v < box[3] for u, v in pts):
                    c.path(pts, closed=True, color=TURN, fill=tint(TURN, 0.5), width=0.7)
                    c.circle(tuple(s), 0.055, color=None, fill="ink")
        c.path([(x, y), (box[2], y), (box[2], box[3]), (x, box[3])], closed=True, color="ink", width=1.0)
        c.text((x + 2.1, y - 0.27), ("oblique", "square", "hexagonal", "a flag", "a leaf", "two discs")[k], size="small")
