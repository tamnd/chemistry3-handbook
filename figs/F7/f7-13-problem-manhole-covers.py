"""F7, Chapter 13, fig:wlp-plates. Six patterns of iron plates."""

import math

import numpy as np
from _f7_13 import R3, cut, page, rect, ring

from chb.figlib import FULL, figure


@figure("f7-13-problem-manhole-covers", size=(FULL, 3.5), kind="drawing",
        alt="Six iron plates. A: round studs in a net of squares. B: short bars, level and upright in turn. C: round studs in rows, each row moved by half a step. D: little windmills in a net of squares. E: angles that point up, each row moved by half a step. F: rows of slanting bars that lean to the right in one row and to the left in the next.")
def f(c):
    page(c, FULL, 3.5)
    def bar(x, y, w, long=0.62, wide=0.17):
        t = math.radians(w)
        u, v = np.array([math.cos(t), math.sin(t)]) * long / 2, np.array([-math.sin(t), math.cos(t)]) * wide / 2
        return [tuple(np.array([x, y]) + s * u + r * v) for s, r in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    def plate(name, i, j):
        if name == "A":
            return [ring(24, 0.2, 0, (0.7 * i, 0.7 * j))]
        if name == "B":
            return [bar(0.62 * i, 0.62 * j, 90 * ((i + j) % 2), 0.8, 0.2)]
        if name == "C":
            return [ring(24, 0.21, 0, (0.72 * (i + (j % 2) / 2), 0.72 * R3 / 2 * j))]
        if name == "D":
            at = (0.95 * i, 0.95 * j)
            return [[(at[0] + x * math.cos(t) - y * math.sin(t), at[1] + x * math.sin(t) + y * math.cos(t)) for x, y in ((0.0, 0.0), (0.36, 0.0), (0.36, 0.2))] for t in (0, math.pi / 2, math.pi, 3 * math.pi / 2)]
        if name == "E":
            at = (0.9 * (i + (j % 2) / 2), 0.48 * j)
            return [[(at[0] + x, at[1] + y) for x, y in ((-0.34, -0.2), (0, 0.06), (0.34, -0.2), (0.34, -0.02), (0, 0.24), (-0.34, -0.02))]]
        return [bar(0.5 * i, 0.62 * j, 55 if j % 2 == 0 else 125, 0.62, 0.16)]
    for k, name in enumerate("ABCDEF"):
        x, y = 0.15 + 4.48 * (k % 3), 4.95 - 4.3 * (k // 3)
        box = (x, y, x + 4.2, y + 3.75)
        c.path(rect(*box), closed=True, color=None, fill="#64748B")
        for i in range(-2, 11):
            for j in range(-2, 11):
                for pts in plate(name, i, j):
                    got = cut([(x + 0.25 + u, y + 0.25 + v) for u, v in pts], box)
                    if len(got) > 2:
                        c.path(got, closed=True, color="#334155", fill="#E2E8F0", width=0.6)
        c.path(rect(*box), closed=True, color="ink", width=1.1)
        c.text((x + 2.1, y - 0.28), name, size="small")
