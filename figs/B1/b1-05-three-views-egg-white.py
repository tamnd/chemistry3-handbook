"""B1, Chapter 5, fig:fld-three-views. Egg white in a pan, its chains, and the balance of one chain."""

import math

import numpy as np
from _b1 import OILY, PROTEIN, STRUT, outline, page, tint
from _b1_05 import spline, thread
from _b1_03 import bar
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("b1-05-three-views-egg-white", size=(FULL, 2.3), kind="three-views",
        alt="Egg white in three views. Left, a dark pan from above with an egg whose white has set. Middle, a magnified circle with open chains that cross and hold each other at "
            "groups of oily dots. Right, a balance of one chain as bars: a long bar up for the lost freedom, a nearly equal long bar down for "
            "the oily surface that is hidden, and a tiny bar down for the rest.")
def draw(c):
    page(c, FULL, 2.3)
    x, y = 2.1, 3.15
    c.polygon([(x - 1.25, y - 1.25), (x - 1.05, y - 1.45), (x - 1.75, y - 2.15), (x - 1.95, y - 1.95)], fill="#4B5563", color="#1F2937", width=0.8)
    c.circle((x, y), 1.8, n=120, fill="#6B7280", color="#1F2937", width=1.4)
    c.circle((x, y), 1.62, n=120, fill="#374151", color=None)
    p = spline(outline(x + 0.05, y, 1.13, seed=8, rough=0.2, n=24), 5)
    c.polygon(p, fill="#FFFFFF", color="#D1D5DB", width=1.4)
    q = (x + 0.15, y + 0.05)
    c.circle(q, 0.47, fill="#F5B324", color="#D08A0B", width=0.9)
    c.circle((q[0] - 0.15, q[1] + 0.17), 0.1, fill="#FBE3A4", color=None)
    # the magnified chains
    X, Y, r = 6.75, 3.15, 1.75
    s = (x + 0.95, y + 0.1)
    c.circle(s, 0.12, n=30, fill=None, color="ink", width=1.0)
    for k in (-1, 1):
        c.segment((s[0], s[1] + 0.12 * k), (X - 0.35, Y + k * (r - 0.03)), color="muted", width=0.7)
    c.circle((X, Y), r, n=120, fill="#F1F7FB", color="ink", width=1.2)
    rng = np.random.default_rng(3)
    knots = np.array([(-0.85, 0.75), (0.25, 1.0), (1.0, 0.3), (-0.15, 0.05), (-1.1, -0.35), (0.65, -0.75), (-0.35, -1.1)]) + (X, Y)
    for w in ((0, 1, 2), (0, 3, 5), (4, 3, 2), (4, 6, 5), (1, 3, 6), (0, 4), (2, 5)):
        first, last = knots[w[0]], knots[w[-1]]
        out = [(X, Y) + (v - (X, Y)) * min(1.32, 0.95 * r / np.linalg.norm(v - (X, Y))) for v in (first, last)]
        pts = [out[0] + rng.normal(0, 0.08, 2)]
        for a, b in zip(w, w[1:]):
            d = knots[b] - knots[a]
            n = np.array([-d[1], d[0]])
            pts += [knots[a] + rng.normal(0, 0.06, 2), *(knots[a] + t * d + rng.uniform(-0.24, 0.24) * n for t in (0.35, 0.65))]
        pts += [last + rng.normal(0, 0.06, 2), out[1] + rng.normal(0, 0.08, 2)]
        thread(c, pts, width=1.9, halo=0.6)
    for k in knots:
        c.circle(k, 0.29, n=40, fill=tint(OILY, 0.75), color=None)
        for n in range(5):
            a = 2 * math.pi * n / 5 + rng.random()
            c.circle(k + 0.155 * np.array([math.cos(a), math.sin(a)]), 0.095, n=24, fill=OILY, color="white", width=0.4)
    # the balance
    x0, y0, k = 9.65, 3.15, 1.75 / 710
    c.segment((x0 - 0.35, y0), (13.1, y0), color="ink", width=1.0)
    bar(c, x0, y0, 0.75, 710 * k, PROTEIN, tint(PROTEIN, 0.5), 1.0)
    bar(c, x0 + 1.15, y0 - 690 * k, 0.75, 690 * k, OILY, tint(OILY, 0.5), 1.0)
    bar(c, x0 + 2.35, y0 - 42 * k, 0.75, 42 * k, "ink", "ink", 1.0)
    c.text((x0 + 0.375, y0 + 1.75), STRUT + "freedom", pos="above", color=PROTEIN, gap=2)
    c.text((x0 + 0.375, y0 + 2.12), STRUT + "lost", pos="above", color=PROTEIN, gap=2)
    c.text((x0 + 1.525, y0 - 1.72), STRUT + "oil hidden", pos="below", color=OILY, gap=2)
    c.text((x0 + 2.725, y0 - 0.12), STRUT + "rest", pos="below", gap=2)
    for a, w in ((x, "to see"), (X, "to think"), (x0 + 1.55, "to count")):
        c.text((a, 0.35), STRUT + w, color="mutedtext")
