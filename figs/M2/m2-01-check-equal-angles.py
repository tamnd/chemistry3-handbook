"""M2, Chapter 1, fig:cub-check-angles. Four outlines; A and C have the same angles."""

import math

import numpy as np
from _m2_01 import FULL, GREY, TWO, letter, page, tint, words
from chb.figlib import figure

SHAPES = (("A", 75, 1.9, 1.7), ("B", 90, 1.9, 1.7), ("C", 75, 1.35, 2.35), ("D", 60, 1.9, 1.7))
assert [s[0] for s in SHAPES if s[1] == 75] == ["A", "C"]


@figure("m2-01-check-equal-angles", size=(FULL, 1.45), kind="drawing",
        alt="Four outlines A, B, C and D with four sides. The angles are 75 and 105 degrees in A and in C, 90 degrees in B, and 60 and 120 degrees in D. A and C have sides of different length.")
def f(c):
    page(c, FULL, 1.45)
    for i, (name, t, a, b) in enumerate(SHAPES):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        p = [np.zeros(2), np.array([a, 0]), np.array([a, 0]) + b * u, b * u]
        m = np.array([1.75 + 3.32 * i, 1.75]) - sum(p) / 4
        p = [m + q for q in p]
        c.polygon(p, fill=tint(TWO, 0.88), color=TWO, width=1.3)
        for k, q in enumerate(p):
            v = p[k - 1] - q
            w = p[(k + 1) % 4] - q
            d = v / np.linalg.norm(v) + w / np.linalg.norm(w)
            words(c, *(q + 0.42 * d / np.linalg.norm(d) * (1.2 if (t if k % 2 == 0 else 180 - t) < 80 else 1)), f"{t if k % 2 == 0 else 180 - t}°", GREY)
        letter(c, 1.75 + 3.32 * i, 0.22, name)
