"""F1, Chapter 9, fig:eig-right-angle-pair. A circle of arrows and its image: a symmetric matrix and one that is not."""

import math

import numpy as np

from _f1_09 import CHAIN, FAST, FIRST, KEEP, OTHER

from chb.figlib import FULL, figure

SYM = np.array([[0, -1], [-1, 3]])
AB = np.array(CHAIN)[:2, :2]
u, v = np.array((3, -4)) / 5, np.array((0, 1))
assert np.allclose(AB @ u, -0.20 * u) and np.allclose(AB @ v, -0.050 * v) and round(math.degrees(math.acos(-(u @ v)))) == 37


@figure("f1-09-right-angle-pair", size=(FULL, 2.6), panels=2, kind="graph",
        alt="Left: a dashed circle and a blue ellipse that is long and leans to the left. A violet line and a green line stand at a right "
            "angle to each other and lie along the two axes of the ellipse. Right: a dashed circle and a blue ellipse that leans to the "
            "left. The two thick lines, one upright and one down to the right, have an angle of 37 degrees, and neither is an axis of "
            "the ellipse, which is drawn about seven times too large against its circle.")
def right_angle_pair(*cs):
    t = np.linspace(0, 2 * math.pi, 181)
    ring = np.array((np.cos(t), np.sin(t)))
    w, e = np.linalg.eigh(SYM)
    for c, m, r, lines, words in zip(cs, (SYM, AB), (0.62, 9.0), ((e[:, 0], e[:, 1]), (v, u)), ("symmetric: a right angle", "not symmetric: 37°"), strict=True):
        c.fixed = 0.93
        a = 0.95 if m is SYM else 1.3                  # the radius of the circle on the page
        s = a if m is SYM else r                       # one factor for the image; right it is enlarged
        for q, k in zip(lines, (KEEP, OTHER if m is SYM else FAST), strict=True):
            c.path([tuple(-q * 3.0 / (1 if m is not SYM else 1)), tuple(q * 3.0)], color=k, width=2.4)
        c.path([tuple(p) for p in (a * ring).T], color="muted", width=1.0, dash="dashed")
        c.path([tuple(p) for p in (s * (m @ ring)).T], color=FIRST, width=1.8)
        if m is SYM:
            p, q = e[:, 0] * 0.35, e[:, 1] * 0.35
            c.path([tuple(p), tuple(p + q), tuple(q)], color="ink", width=1.0)
        else:
            g = np.linspace(math.pi / 2, math.pi / 2 + math.radians(36.87), 20)
            c.path([(1.9 * math.cos(z), 1.9 * math.sin(z)) for z in g], color="ink", width=1.0)
            c.text((-0.75, 2.15), "37°", pos="center", gap=0)
        c.view(-3.4, 3.4, -3.05, 3.05)
        c.caption = words
