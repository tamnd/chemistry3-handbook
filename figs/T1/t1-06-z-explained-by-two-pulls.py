"""T1, Chapter 6, Section 2. Molecules at three pressures: far apart, near enough to attract, and packed."""

import math
import random

from _t1 import ENERGY, page
from _t1_06 import GREY, panel, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.0
CASES = (("thin gas", 6, 0.34, "they hardly meet", r"$Z \approx 1$"), ("middle pressure", 11, 0.2, "attraction wins", "$Z < 1$"),
         ("high pressure", 36, 0.02, "their size wins", "$Z > 1$"))


def crowd(n, r, box):
    """n balls that lie close together without order: thrown at random, then pushed apart until none covers another."""
    dice = random.Random(5)
    spots = [[dice.uniform(box[0] + r, box[2] - r), dice.uniform(box[1] + r, box[3] - r)] for _ in range(n)]
    for _ in range(4000):
        worst = 0.0
        for i in range(n):
            for j in range(i):
                dx, dy = spots[i][0] - spots[j][0], spots[i][1] - spots[j][1]
                d = math.hypot(dx, dy) or 1e-6
                short = 2.06 * r - d
                if short > 0:
                    worst = max(worst, short)
                    for spot, sign in ((spots[i], 0.5), (spots[j], -0.5)):
                        spot[0] += sign * short * dx / d
                        spot[1] += sign * short * dy / d
        for spot in spots:
            spot[0] = min(max(spot[0], box[0] + 1.1 * r), box[2] - 1.1 * r)
            spot[1] = min(max(spot[1], box[1] + 1.1 * r), box[3] - 1.1 * r)
        if worst < 0.01 * r:
            break
    assert worst < 0.05 * r, worst
    return [tuple(spot) for spot in spots]


@figure("t1-06-z-explained-by-two-pulls", size=(FULL, H), kind="particles",
        alt="Three boxes. In the thin gas six molecules are far apart, and Z is about 1. At a middle pressure eleven molecules are nearer to each other, small arrows between neighbours show their attraction, and Z is below 1. At a high pressure thirty-six molecules lie close together without order, and Z is above 1.")
def way(c):
    page(c, FULL, H)
    for k, (name, n, gap, why, z) in enumerate(CASES):
        x = 0.25 + 4.4 * k
        panel(c, x, 0.75, x + 4.15, 7.3, name)
        box = (x + 0.35, 2.55, x + 3.8, 6.4)
        c.path([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], closed=True, width=1.1, fill="white")
        r = 0.27
        if k < 2:
            spots = [(u, v) for u, v, _ in pt.scatter([[(r, 0.0, 0.0)]] * n, (box[0] + 0.05, box[1] + 0.05, box[2] - 0.05, box[3] - 0.05), seed=(8, 1)[k], gap=gap)]
        else:
            spots = crowd(n, r, box)
        for u, v in spots:
            c.circle((u, v), r, color=GREY, width=1.0, fill=tint(GREY, 0.7))
        if k == 1:
            for i, p in enumerate(spots):
                for q in spots[i + 1:]:
                    d = math.dist(p, q)
                    if 0.7 < d < 1.15:
                        a, b = (((d - s) * p[0] + s * q[0]) / d for s in (r, d - r)), (((d - s) * p[1] + s * q[1]) / d for s in (r, d - r))
                        (ax, bx), (ay, by) = a, b
                        m = ((ax + bx) / 2, (ay + by) / 2)
                        c.path([(ax, ay), m], color=ENERGY, width=1.3, arrow="->")
                        c.path([(bx, by), m], color=ENERGY, width=1.3, arrow="->")
        words(c, x + 2.07, 1.95, why)
        words(c, x + 2.07, 1.3, z)
    pt.not_to_scale(c, (6.73, 0.35))
