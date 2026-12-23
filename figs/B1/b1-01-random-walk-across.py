"""B1, Chapter 1, fig:cel-walk: the still picture of interactive/random-walk. One walk in space, seen from above, after 1, 4 and 16
parts of the time. Simulated with a fixed seed: 400 steps of one length, each in a direction by chance."""

import math

import numpy as np
from _b1 import STRUT, page
from _b1_01 import frame

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

PART, S = 25, 0.0827                                  # steps in one part of the time, and cm for one step
SIDE, LOW = 4.3, 0.75


def walk(seed, n=16 * PART):
    v = np.random.default_rng(seed).normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    return np.vstack([np.zeros(3), np.cumsum(v, axis=0)])


def typical(n):
    """The root of the mean square of the distance after n steps as it is seen from above: two of the three directions."""
    return math.sqrt(2 * n / 3)


WALK = walk(353)[:, :2]
many = np.array([np.hypot(*walk(s)[-1, :2]) for s in range(2000)])
assert abs(math.sqrt(np.mean(many ** 2)) / typical(400) - 1) < 0.03                 # the rule holds for 2000 walks


@figure("b1-01-random-walk-across", size=(FULL, 2.3), kind="particles",
        alt="Three squares of one scale with the crooked path of one protein after 1, 4 and 16 parts of the time. An open circle marks the start and a dot the end. A dashed circle marks the typical distance. Its radius is 1, 2 and 4 units, and the path has turned back on itself many times.")
def f(c):
    page(c, FULL, 2.3)
    for k, m in enumerate((1, 4, 16)):
        x = 0.04 + (SIDE + 0.24) * k
        frame(c, x, LOW, SIDE, SIDE, fill="#EEF5FB", color="light", layer=BACK)
        mid = np.array([x + SIDE / 2, LOW + SIDE / 2])
        way = mid + S * WALK[:m * PART + 1]
        assert np.abs(way - mid).max() < SIDE / 2 - 0.05
        c.circle(mid, S * typical(m * PART), n=90, fill=None, color="accent", width=0.9, dash="dashed")
        c.path(way, color="muted", width=0.6)
        c.circle(mid, 0.1, fill="#FFFFFF", color="ink", width=1.2)
        c.circle(way[-1], 0.1, fill="ink", color=None)
        c.text((x + SIDE / 2, LOW + SIDE + 0.35), STRUT + (f"after {m} parts of the time" if m > 1 else "after 1 part of the time"))
    for x, words, fill in ((0.3, "start", "#FFFFFF"), (2.0, "end", "ink")):
        c.circle((x, 0.35), 0.1, fill=fill, color="ink", width=1.2)
        c.text((x + 0.2, 0.35), STRUT + words, pos="right", gap=0)
    c.segment((3.5, 0.35), (4.2, 0.35), color="accent", width=0.9, dash="dashed")
    c.text((4.35, 0.35), STRUT + "typical distance: 1, 2 and 4 units", pos="right", gap=0)
