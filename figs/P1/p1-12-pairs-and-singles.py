"""P1, Chapter 12, fig:mag-pairs-and-singles. Electrons as small magnets, in pairs and single, without and with a field."""

import math

import numpy as np
from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure, tint


def needle(c, x, y, angle, color, half=0.27):
    u = half * np.array([math.cos(angle), math.sin(angle)])
    c.arrow(np.array([x, y]) - u, np.array([x, y]) + u, color=color, width=1.4)


@figure("p1-12-pairs-and-singles", size=(FULL, 1.5), kind="drawing",
        alt="Three fields with twelve places each. In the first each place has two opposite arrows. In the second each "
            "place has one arrow, and the arrows point in all directions. In the third a magnet is near, and most of "
            "the arrows point up along it.")
def pairs_and_singles(c):
    c.fixed = 1.0
    rng = np.random.default_rng(5)
    spots = [(0.45 + 0.85 * i, 0.4 + 0.75 * j) for j in range(3) for i in range(4)]
    for k, (title, foot) in enumerate((("pairs", "sum: nothing"), ("singles, no magnet", "sum: almost nothing"),
                                       ("singles near a magnet", "sum: a small magnet"))):
        x0 = 4.2 * k
        c.rounded_rect(x0, 0, x0 + 3.45, 2.3, 0.15, color="muted", width=0.6, fill=tint("muted", 0.92))
        c.text((x0 + 1.72, 2.3), title, pos="above", gap=3)
        c.text((x0 + 1.72, 0), foot, pos="below", gap=3)
        start = rng.uniform(0, 2 * math.pi)
        for i, (x, y) in enumerate(spots):
            if k == 0:
                t = rng.uniform(0, math.pi)
                n = 0.09 * np.array([-math.sin(t), math.cos(t)])
                needle(c, x0 + x + n[0], y + n[1], t, DOWN)
                needle(c, x0 + x - n[0], y - n[1], t + math.pi, UP)
            elif k == 1:
                needle(c, x0 + x, y, start + (i * 5 % 12) * math.pi / 6, UP)
            else:
                needle(c, x0 + x, y, (-1 if i in (2, 9) else 1) * math.pi / 2 + rng.uniform(-0.45, 0.45), UP)
    c.arrow((12.2, 0.35), (12.2, 1.95), color="ink", width=1.8)
    c.text((12.2, 1.15), "field", pos="right", gap=4)
