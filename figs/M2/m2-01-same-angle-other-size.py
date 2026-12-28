"""M2, Chapter 1, fig:cub-same-angle. Three outlines whose sides are pushed out or in without a turn: all angles agree."""

import math

import numpy as np
from _m2_01 import FULL, GREY, ONE, lines, page, tint, words
from chb.figlib import figure

FACES = (0, 55, 90, 180, 235, 270)                          # the directions in which the six faces look, degrees


def outline(far):
    """The corners of the outline whose faces look into FACES and lie at the distances `far` from the middle."""
    out = []
    for i in range(6):
        j = (i + 1) % 6
        a, b = (np.array([math.cos(math.radians(FACES[k])), math.sin(math.radians(FACES[k]))]) for k in (i, j))
        out.append(np.linalg.solve([a, b], [far[i], far[j]]))
    return out


def angles(p):
    out = []
    for i in range(6):
        u, v = p[i - 1] - p[i], p[(i + 1) % 6] - p[i]
        out.append(round(math.degrees(math.acos(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))))
    return out


@figure("m2-01-same-angle-other-size", size=(FULL, 1.95), kind="drawing",
        alt="Three outlines with six sides each. The sides have different lengths, and the angles 125, 145, 90, 125, 145 and 90 degrees stand in the corners of all three.")
def f(c):
    page(c, FULL, 1.95)
    shapes = ((1.5, 1.3, 1.5, 1.5, 1.3, 1.5), (2.0, 1.25, 1.2, 2.0, 1.15, 1.2), (1.35, 0.55, 1.55, 1.35, 1.35, 1.55))
    for x, far, name in zip((2.2, 6.75, 11.3), shapes, ("grown on all sides", "one long", "one with a large slope"), strict=True):
        p = outline(far)
        assert angles(p) == [125, 145, 90, 125, 145, 90]
        m = np.mean(p, axis=0)
        q = [np.array([x, 2.75]) + v - m for v in p]
        c.polygon(q, fill=tint(ONE, 0.86), color=ONE, width=1.3)
        for i, a in enumerate(angles(p)):
            w = np.array([x, 2.75]) - q[i]
            words(c, *(q[i] + 0.52 * w / np.linalg.norm(w)), f"{a}°", GREY)
        words(c, x, 0.55, name)
    lines(c, 6.75, 0.12, ["the same six angles in each"], GREY)
