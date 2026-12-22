"""P1, Chapter 1, fig:ato-kicks. A grain among molecules at two moments, with the pushes and what is left of them."""

import math
import random

import numpy as np
from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

R, SMALL, BOX = 1.35, 0.17, 5.9
N, SEEDS = 24, (30, 13)               # places round the grain where a molecule can hit, and the two moments


def crowd(seed, n=330, rounds=400):
    """Places of n molecules in the box round the grain. They begin at random and push each other apart until they touch."""
    rnd = np.random.default_rng(seed)
    p = rnd.random((n, 2)) * (BOX - 2 * SMALL) + SMALL
    mid, far = np.array([BOX / 2, BOX / 2]), R + SMALL
    for _ in range(rounds):
        d = p[:, None] - p[None]
        dist = np.hypot(d[..., 0], d[..., 1]) + np.eye(n)
        over = np.maximum(2.04 * SMALL - dist, 0) * (1 - np.eye(n))
        p += 0.3 * (d / dist[..., None] * over[..., None]).sum(axis=1)
        q = p - mid
        r = np.hypot(*q.T)[:, None]
        p = np.clip(np.where(r < far, mid + q / r * far, p), SMALL, BOX - SMALL)
    return p


def moment(c, x0, seed, words):
    """The crowd round the grain. Each of the N places has a hit of random strength, and the big arrow is their sum."""
    mid = (x0 + BOX / 2, BOX / 2)
    for x, y in crowd(seed):
        c.circle((x0 + x, y), SMALL, fill=tint(MARK, 0.72), color=MARK, width=0.4)
    c.circle(mid, R, fill=tint(GRAIN, 0.35), color=GRAIN, width=1.0)
    rnd, sx, sy = random.Random(seed), 0.0, 0.0
    for k in range(N):
        a, f = 2 * math.pi * k / N, 0.2 + 0.55 * rnd.random()
        sx, sy = sx - f * math.cos(a), sy - f * math.sin(a)
        c.arrow((mid[0] + (R - 0.02) * math.cos(a), mid[1] + (R - 0.02) * math.sin(a)),
                (mid[0] + (R - f) * math.cos(a), mid[1] + (R - f) * math.sin(a)), width=0.8)
    c.arrow(mid, (mid[0] + 0.8 * sx, mid[1] + 0.8 * sy), color="accent", width=2.4)
    c.text((mid[0], -0.45), words)
    return sx, sy


@figure("p1-01-kicks-on-a-grain", size=(FULL, 2.8), kind="particles",
        alt="A large orange grain in a crowd of small touching balls, drawn at two moments. Short arrows of different "
            "length push on the grain from all sides. The sum of the pushes is a thick arrow, and it has another "
            "direction in the second picture.")
def kicks(c):
    a = moment(c, 0.0, SEEDS[0], "one moment")
    b = moment(c, BOX + 0.9, SEEDS[1], "the next moment")
    assert math.hypot(*a) > 0.6 and math.hypot(*b) > 0.6 and a[0] * b[0] + a[1] * b[1] < 0
