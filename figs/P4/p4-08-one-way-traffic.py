"""P4, Chapter 8, fig:pas-one-way-traffic. Both valleys full, and the right valley empty: the stream from the left is the same."""

import random

from _p4_08 import BACK, FORWARD, FULL, GREY, SMALL, land, math, np, page, text, tint

from chb.figlib import figure

H = 2.6
W = 6.35


def ground(u):
    """The height of the ground, for u from 0 (left edge) to W (right edge)."""
    return 1.25 + 2.55 * math.exp(-((u - W / 2) / 0.95) ** 2)


def crowd(c, x0, a, b, n, color, seed):
    """n molecules in a valley, more of them near the floor."""
    rng, put = random.Random(seed), []
    while len(put) < n:
        u, h = rng.uniform(a, b), rng.expovariate(1 / 0.42)
        y = ground(u) + 0.13 + h
        if y < 3.7 and all(math.dist((u, y), q) > 0.23 for q in put):
            put.append((u, y))
    for u, y in put:
        c.circle((x0 + u, y), 0.1, n=30, color=color, fill=tint(color, 0.6), width=0.7)


@figure("p4-08-one-way-traffic", size=(FULL, H), kind="particles",
        alt="Two pictures of a hill between two valleys. Left, both valleys are full of molecules, and at the top one stream goes to the right and one of the same size to the left. "
            "Right, the right valley is empty, and only the stream to the right is there. It has the same size as before.")
def traffic(c):
    page(c, FULL, H)
    for x0, full, head in ((0.1, True, "in balance"), (7.0, False, "at the start of a reaction")):
        land(c, [(x0 + u, ground(u)) for u in np.linspace(0, W, 120)], 0.6)
        crowd(c, x0, 0.2, 2.1, 26, FORWARD, 11)
        if full:
            crowd(c, x0, W - 2.1, W - 0.2, 26, BACK, 12)
        m = x0 + W / 2
        c.arrow((m - 0.95, 4.35), (m + 0.95, 4.35), color=FORWARD, width=3.0)
        if full:
            c.arrow((m + 0.95, 4.85), (m - 0.95, 4.85), color=BACK, width=3.0)
        text(c, m, 6.15, head, "ink")
        text(c, m, 5.4, "as many to the right as to the left" if full else "the stream from the left is the same", "muted", size=SMALL)
        text(c, x0 + 1.15, 0.88, "left valley", "ink", size=SMALL)
        text(c, x0 + W - 1.15, 0.88, "right valley" + ("" if full else ", empty"), "ink", size=SMALL)
