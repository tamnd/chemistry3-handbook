"""P1, Chapter 1, fig:ato-problem-melted. A solid metal and four drawings of it after melting. One of them is possible."""

import random

import numpy as np
from _p1_01 import MARK

from chb.figlib import FULL, figure, tint

METAL, EDGE = tint("ink", 0.62), "ink"
W, R = 2.6, 0.19
N = 20


def solid(x0):
    return [(x0 + W / 2 + (i - 2) * 2 * R, R + 0.02 + j * 2 * R) for j in range(4) for i in range(5)]


def liquid(n, seed=8, rounds=6000):
    """n balls that lie loosely on the floor of the box, without a pattern: they sink, shake and push each other apart."""
    rnd = np.random.default_rng(seed)
    p = np.column_stack([rnd.uniform(R, W - R, n), rnd.uniform(R, W, n)])
    for k in range(rounds):
        calm = 1 - k / rounds
        p += rnd.normal(0, 0.02 * calm, (n, 2))
        p[:, 1] -= 0.004 * calm
        d = p[:, None] - p[None]
        dist = np.hypot(d[..., 0], d[..., 1]) + np.eye(n)
        over = np.maximum(2.04 * R - dist, 0) * (1 - np.eye(n))
        p += 0.4 * (d / dist[..., None] * over[..., None]).sum(axis=1)
        p = np.clip(p, R + 0.02, W - R - 0.02)
    gap = np.hypot(*(p[:, None] - p[None]).transpose(2, 0, 1)) + 9 * np.eye(n)
    assert gap.min() > 1.98 * R                           # no two atoms overlap
    return p


@figure("p1-01-problem-melted", size=(FULL, 1.75), kind="particles",
        alt="Five equal open boxes. In the first, named solid, 20 balls stand in rows. In A the 20 balls stand in the same rows "
            "and each has become a flat drop. In B 20 balls of the same size lie close together without a pattern. In C "
            "20 balls are far apart in a coloured liquid. In D there are 12 balls without a pattern.")
def melted(c):
    for k, name in enumerate(("solid", "A", "B", "C", "D")):
        x0 = k * (W + 0.42) + (0.35 if k else 0)
        if name == "C":
            c.path([(x0, 0), (x0 + W, 0), (x0 + W, 2.75), (x0, 2.75)], closed=True, fill=tint(MARK, 0.8), color=None)
        c.path([(x0, 3.0), (x0, 0), (x0 + W, 0), (x0 + W, 3.0)], width=0.9)
        if name == "A":
            for x, y in solid(x0):
                drop = [(-0.95, -0.7), (-0.54, 0.12), (0, 0.54), (0.54, 0.12), (0.95, -0.7), (0, -0.92)]
                c.path([(x + a * R, y + b * R) for a, b in drop], closed=True, smooth=True, fill=METAL, color=EDGE, width=0.6)
        else:
            if name == "solid":
                at = solid(x0)
            elif name == "C":
                rnd, at = random.Random(4), []
                while len(at) < N:
                    p = (x0 + rnd.uniform(0.23, W - 0.23), rnd.uniform(0.23, 2.5))
                    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (2.25 * R) ** 2 for q in at):
                        at.append(p)
            else:
                at = [(x0 + x, y) for x, y in liquid(N if name == "B" else 12)]
            for p in at:
                c.circle(p, R, fill=METAL, color=EDGE, width=0.6)
        c.text((x0 + W / 2, -0.4), name)
