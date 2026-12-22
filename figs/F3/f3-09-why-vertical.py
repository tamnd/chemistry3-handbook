"""F3, Chapter 9, fig:fit-why-vertical. The vertical distance keeps its meaning when a scale changes; the shortest does not."""

import math

from _f3_09 import LINE, READ, REST, frame, near, straight

from chb.figlib import WIDE, figure

A, B, P = 20.0, 1.0, (60.0, 110.0)          # a line, and one point above it, in the units of the axes
FULL_X, FULL_Y = 120.0, 150.0


def foot(box):
    """The foot of the shortest distance on the paper, in the units of the axes, for this size of the plot."""
    kx, ky = (box[2] - box[0]) / FULL_X, (box[3] - box[1]) / FULL_Y
    m = B * ky / kx
    dx = m * (P[1] - A - B * P[0]) * ky / (1 + m * m)
    return P[0] + dx / kx, A + B * (P[0] + dx / kx)


TALL, FLAT = (0, 0, 4.4, 4.2), (0, 0, 4.4, 2.2)
assert near(foot(TALL)[0], 71.1, 1) and near(foot(FLAT)[0], 64.1, 1)


@figure("f3-09-why-vertical", size=(WIDE, 2.4), panels=2, cols=2, kind="graph",
        alt="One line and one point above it, drawn on two graphs of the same width. On the left graph the time axis is tall, "
            "on the right it is half as tall. The vertical distance ends at the same place of the line in both. The "
            "shortest way over the paper ends farther to the right in the tall graph than in the flat one.")
def why_vertical(*cs):
    for c, box, name in zip(cs, (TALL, FLAT), ("a tall graph", "a flat graph"), strict=True):
        f = frame(c, (0, FULL_X), (0, FULL_Y), box, x="x", y="y", xticks=(0, 40, 80, 120), yticks=(0, 50, 100, 150))
        straight(f, A, B, 0, 118)
        q = foot(box)
        v, w = f(*q) - f(*P), f(1, A + B) - f(0, A)
        assert abs(v @ w) < 1e-9 * math.hypot(*v) * math.hypot(*w) + 1e-9      # a right angle on the paper
        c.segment(f(*P), f(*q), color="muted", width=1.0, dash="dashed")
        c.segment(f(*P), f(P[0], A + B * P[0]), color=REST, width=1.6)
        f.point(*P, color=READ, r=2.6)
        f.point(P[0], A + B * P[0], color=LINE, r=1.5)
        f.point(*q, color="muted", r=1.5)
        c.caption = name
