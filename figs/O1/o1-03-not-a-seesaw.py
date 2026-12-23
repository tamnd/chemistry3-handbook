"""O1, Chapter 3, fig:whe-seesaw. A ball that rolls on a seesaw, and a load that is spread on a level plank."""

import math

import numpy as np
from _o1_03 import RICH, cross, hook, page, sign, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def plank(c, x, y, angle, spread=False):
    t = math.radians(angle)
    u, n = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
    p = np.array([x, y])
    c.polygon([p, p + (-0.35, -0.75), p + (0.35, -0.75)], fill="light", color="muted", width=0.8)
    a, b = p - 1.4 * u, p + 1.4 * u
    c.polygon([a, b, b + 0.09 * n, a + 0.09 * n], fill="ink", color=None)
    if spread:
        for s in (-1, 1):
            q = p + 1.12 * s * u + 0.42 * n
            c.circle(q, 0.33, n=48, fill=tint(RICH, 0.7), color=RICH, width=0.7)
            words(c, *q, r"$-\frac{1}{2}$")
        return
    q = p + (1.1 if angle < 0 else -1.1) * u + 0.42 * n
    c.circle(q, 0.33, n=48, fill=tint(RICH, 0.35), color=RICH, width=0.7)
    sign(c, *q, False, "ink", 0.13, 1.5)


@figure("o1-03-not-a-seesaw", size=(FULL, 1.6), kind="drawing",
        alt="On the left, with a cross: a seesaw twice, once with a red ball with a minus on its left end that is down, once with the ball on the right end. Two "
            "arrows, there and back, stand between. On the right, with a hook: a level plank with a pale red ball at both ends, each with one half of a minus.")
def seesaw(c):
    page(c, FULL, 1.6)
    y = 2.35
    plank(c, 1.75, y, 13)
    c.path([(3.4, y + 0.09), (4.1, y + 0.09)], color="ink", width=0.8, arrow="->")
    c.path([(4.1, y - 0.09), (3.4, y - 0.09)], color="ink", width=0.8, arrow="->")
    plank(c, 5.75, y, -13)
    c.segment((8.05, 0.5), (8.05, 3.7), color="light", width=0.8)
    plank(c, 10.6, y, 0, spread=True)
    cross(c, 2.55, 0.62, 0.15)
    words(c, 2.9, 0.62, "now left, now right", "ink", "right")
    hook(c, 9.35, 0.62, 0.17)
    words(c, 9.75, 0.62, "both, at all times", "ink", "right")
