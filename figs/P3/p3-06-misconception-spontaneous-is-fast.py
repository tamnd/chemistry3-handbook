"""P3, Chapter 6, fig:gib-misconception-spontaneous-is-fast. Diamond and graphite as two valleys with a wall between them."""

import numpy as np

from _p3_06 import FREE, GREY, HEAT, STOCK, dot, page, say

from chb.figlib import WIDE, figure

H = 2.7


@figure("p3-06-misconception-spontaneous-is-fast", size=(WIDE, H), kind="drawing",
        alt="A path between two valleys. The left one, diamond, lies a little higher than the right one, graphite. A high wall stands between them. A ball rests in the left valley. The small difference of the valleys is 2.90 "
            "kilojoules per mole. The wall is marked as not to scale.")
def valleys(c):
    page(c, WIDE, H)
    xs = np.array([0.4, 1.3, 2.4, 3.4, 4.7, 6.0, 7.1, 8.3, 9.3])
    ys = np.array([3.2, 1.95, 1.5, 2.1, 5.35, 1.7, 0.75, 1.2, 2.6])
    slopes = np.array([-2.2, -0.9, 0.0, 1.9, 0.0, -1.9, 0.0, 0.8, 1.8])
    pts = []
    for i in range(len(xs) - 1):
        h = xs[i + 1] - xs[i]
        for u in np.linspace(0, 1, 30):
            pts.append((xs[i] + h * u, (1 + 2 * u) * (1 - u) ** 2 * ys[i] + u * (1 - u) ** 2 * h * slopes[i] + u * u * (3 - 2 * u) * ys[i + 1] + u * u * (u - 1) * h * slopes[i + 1]))
    c.path(pts, color=STOCK, width=1.8)
    assert min(y for x, y in pts if x < 4) == 1.5 or abs(min(y for x, y in pts if x < 4) - 1.5) < 0.01
    dot(c, (2.4, 1.72), FREE, 0.2)
    c.segment((2.4, 1.5), (9.6, 1.5), color=GREY, width=0.6, dash="dashed")
    c.segment((7.1, 0.75), (9.6, 0.75), color=GREY, width=0.6, dash="dashed")
    c.arrow((9.5, 1.5), (9.5, 0.75), color=FREE, width=1.4)
    say(c, 10.75, 0.35, r"$\Delta G = -2.90$ kJ/mol", FREE, "left", gap=0, size="footnotesize")
    say(c, 2.4, 1.1, "diamond")
    say(c, 6.6, 0.35, "graphite")
    say(c, 4.7, 5.9, "a high wall", HEAT)
    say(c, 5.5, 4.9, "not to scale", "mutedtext", "right", gap=0, size="footnotesize")
