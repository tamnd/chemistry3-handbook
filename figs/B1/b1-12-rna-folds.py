"""B1, Chapter 12, fig:dna-rna-folds. A strand of RNA that pairs with itself, and the plan of a transfer RNA of 76 units."""

import math

import numpy as np
from _b1 import RNA, page, tint
from _b1_12 import GREY, heading, say
from chb.figlib import FULL, figure

H, STEM, LOOP = 3.45, "GGCAU", "UCAAG"
D, W = 0.285, 0.21                                          # the way from unit to unit and half the width of a stem, in cm


def ring(p, q, n, step, side=1):
    """n places on a round loop that leaves at p and comes back at q, to the left of the way from p to q, or to the right for side=-1."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    chord = math.dist(p, q)
    r = ((n + 1) * step + chord) / (2 * math.pi)
    gap = 2 * math.asin(chord / 2 / r)
    u = (q - p) / chord
    o = (p + q) / 2 + side * np.array([-u[1], u[0]]) * r * math.cos(gap / 2)
    start = math.atan2(*(p - o)[::-1])
    return [o + r * np.array([math.cos(a), math.sin(a)]) for a in (start - side * (2 * math.pi - gap) * (k + 1) / (n + 1) for k in range(n))]


def plan():
    """The places of the 76 units around the middle of the plan, by number."""
    a = 0.62
    at = {}
    for i in range(1, 8):
        at[i] = (-W, a + (7 - i) * D)
        at[73 - i] = (W, a + (7 - i) * D)
    for k in range(4):
        at[73 + k] = (W + 0.1 * (k + 1), a + 6 * D + 0.25 * (k + 1))
        at[10 + k], at[25 - k] = (-a - k * D, W), (-a - k * D, -W)
    for k in range(5):
        at[27 + k], at[43 - k] = (-W, -a - k * D), (W, -a - k * D)
        at[49 + k], at[65 - k] = (a + k * D, -W), (a + k * D, W)
    at[8], at[9] = (-W - 0.06, a - 0.2), (-a + 0.2, W + 0.06)
    at[26] = (-(a + W) / 2 + 0.05, -(a + W) / 2 + 0.05)
    for first, last, n in ((13, 22, 8), (31, 39, 7), (53, 61, 7)):
        for k, q in enumerate(ring(at[first], at[last], n, D, -1)):
            at[first + 1 + k] = q
    for k, q in enumerate(((1.57, -2.6), (2.45, -3.05), (3.38, -2.96), (3.52, -2.08), (2.78, -1.53))):
        at[44 + k] = (q[0] * D, q[1] * D)
    return {k: np.array(v, float) for k, v in at.items()}


PAIRS = [(i, 73 - i) for i in range(1, 8)] + [(10 + k, 25 - k) for k in range(4)] + [(27 + k, 43 - k) for k in range(5)] + [(49 + k, 65 - k) for k in range(5)]


@figure("b1-12-rna-folds", size=(FULL, H), kind="drawing",
        alt="Left, a purple strand goes up with the letters G G C A U, around a loop with U C A A G, and down with A U G C C. Five short bars join G with C, G with C, C with G, A with U and U with A. Its two ends at the foot are marked 5 prime and 3 prime. Right, a plan of 76 small discs in the form of a cross: four stems with bars between their two strands, and three of them end in round loops. Both ends of the chain are at the top.")
def f(c):
    page(c, FULL, H)
    x, y, up, half = 2.75, 1.55, 0.88, 0.62
    left = [np.array([x - half, y + up * k]) for k in range(5)]
    right = [np.array([x + half, y + up * k]) for k in range(5)]
    loop = ring(left[-1], right[-1], 5, up)
    way = [*left, *loop, *right[::-1]]
    letters = STEM + LOOP + "".join({"A": "U", "U": "A", "G": "C", "C": "G"}[a] for a in reversed(STEM))
    c.path(way, color=RNA, width=1.8)
    for p, q in zip(left, right, strict=True):
        c.segment(p, q, color=tint(RNA, 0.35), width=2.4)
    for p, a in zip(way, letters, strict=True):
        c.circle(p, 0.25, color=RNA, width=1.1, fill=tint(RNA, 0.86))
        heading(c, p[0], p[1], a, RNA)
    say(c, left[0][0], y - 0.55, r"5$'$", GREY)
    say(c, right[0][0], y - 0.55, r"3$'$", GREY)
    say(c, x + half + 0.45, y + 2 * up, "stem", GREY, "right")
    say(c, x + 1.35, loop[2][1] - 0.5, "loop", GREY, "right")
    o = np.array([9.35, 4.55])
    at = {k: o + 1.15 * v for k, v in plan().items()}
    c.path([at[k] for k in range(1, 77)], color=RNA, width=1.2)
    for a, b in PAIRS:
        c.segment(at[a], at[b], color=tint(RNA, 0.35), width=1.6)
    for p in at.values():
        c.circle(p, 0.115, color="white", width=0.4, fill=RNA)
    say(c, at[1][0] - 0.38, at[1][1] + 0.05, r"5$'$", GREY)
    say(c, at[76][0] + 0.38, at[76][1], r"3$'$", GREY)
    say(c, 9.35, 0.6, "76 units in one chain", GREY)
