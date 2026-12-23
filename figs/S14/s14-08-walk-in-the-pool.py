"""S14, Chapter 8, fig:met-walk-in-the-pool. The way of one electron with the same steps, without a battery and with one."""

import math

import numpy as np
from _s14_08 import FILL, MARK, MINUS, PLUS, POOL, STRUT, bars, core, electron, packed, page

from chb.figlib import FULL, figure

N, STEP, DRIFT = 12, 1.25, 0.21                                    # steps, their length in cm, and the drift for one step


def legs(seed):
    """Steps of equal length in directions by chance. Their sum is zero, because the mean is taken off."""
    a = np.random.default_rng(seed).uniform(0, 2 * math.pi, N)
    s = STEP * np.stack([np.cos(a), np.sin(a)], axis=1)
    return s - s.mean(axis=0)


@figure("s14-08-walk-in-the-pool", size=(FULL, 2.3), kind="particles",
        alt="Two layers of pale cores with the zigzag way of one electron. On the left, without a battery, the way ends where it began. On the right, with a plus plate at the right side, "
            "the same zigzag ends farther to the right, and an arrow marks the drift.")
def walk_in_the_pool(c):
    page(c, FULL, 2.3)
    walk = legs(14)
    for k, x0 in enumerate((0.25, 7.05)):
        c.rounded_rect(x0, 1.2, x0 + 5.7, 5.3, 0.2, fill=POOL, color=None, layer=FILL)
        for p in packed(x0 + 0.6, 1.75, 4, 5, 1.0):
            core(c, p, r=0.22, pale=True)
        way = np.concatenate([[[0, 0]], np.cumsum(walk + (k * DRIFT, 0), axis=0)])
        mid = np.cumsum(walk, axis=0)
        way = way + (x0 + 2.85 - 1.25 * k - (mid[:, 0].max() + mid[:, 0].min()) / 2 * (1 - k), 3.25 - (mid[:, 1].max() + mid[:, 1].min()) / 2)
        for a, b in zip(way, way[1:]):
            c.arrow(tuple(a), tuple(b), color=MINUS, width=1.1)
        electron(c, *way[0], 0.13)
        if k:
            electron(c, *way[-1], 0.13)
            c.arrow((way[0][0], 1.45), (way[-1][0], 1.45), color=MARK, width=2.2)
            c.text(((way[0][0] + way[-1][0]) / 2, 0.95), STRUT + "drift", color=MARK)
            c.rounded_rect(x0 + 5.85, 1.2, x0 + 6.15, 5.3, 0.05, fill=PLUS, color=None)
            bars(c, x0 + 6.0, 3.25, 0.1, True)
        c.text((x0 + 2.85, 0.4), STRUT + ("without a battery" if not k else "with a battery"))
