"""M1, Chapter 10: blocks in a shoe sole."""

import math
import random

import numpy as np
from _m1_10 import BACK, ONE, bead, lines, page, panel, strand, tint, words

from chb.figlib import FULL, figure


H = 2.9


@figure("m1-10-blocks-in-a-shoe-sole", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: one chain with four dark beads at each end and ten light beads between them. Right: a field with seven round balls of dark beads. Light, wavy pieces of chain run from ball to ball.")
def sole(c):
    page(c, FULL, H)
    words(c, 2.45, 5.7, "one chain")
    strand(c, 0.05, 4.6, "aaaa" + "b" * 10 + "aaaa", "", step=0.25, start=False)
    for x, what in ((0.7, "hard"), (2.45, "soft"), (4.2, "hard")):
        words(c, x, 3.95, what, "mutedtext")
    lines(c, 2.45, 2.0, ("Each ball is a knot.", "It holds the hard ends", "of many chains."), "mutedtext")
    panel(c, 5.4, 0.3, 13.2, 7.05)
    balls = [(6.5, 1.5), (9.3, 1.25), (12.1, 1.6), (7.7, 3.7), (10.7, 3.75), (6.6, 5.9), (9.4, 6.0), (12.1, 5.8)]
    ways = [(0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (3, 5), (3, 6), (4, 6), (4, 7), (5, 6), (6, 7), (0, 3), (2, 4), (4, 7), (3, 5)]
    turns = [0] * len(balls)
    share = [sum(k in w for w in ways) for k in range(len(balls))]
    dice = random.Random(3)

    def slot(k, q):
        """The next free sector of a ball, and three places on a line from its middle to its edge."""
        return math.atan2(q[1] - balls[k][1], q[0] - balls[k][0])
    seen = {}
    for a, b in ways:
        n = seen[(a, b)] = seen.get((a, b), 0) + 1
        p, q = np.array(balls[a]), np.array(balls[b])
        s = 0.0 if ways.count((a, b)) == 1 else (0.38 if n == 1 else -0.38)
        u, w = slot(a, q) + s, slot(b, p) - s
        start, stop = p + 0.62 * np.array((math.cos(u), math.sin(u))), q + 0.62 * np.array((math.cos(w), math.sin(w)))
        side = np.array((-(stop - start)[1], (stop - start)[0])) / np.linalg.norm(stop - start)
        flip, places = dice.choice((-1, 1)), []
        for t in np.linspace(0, 1, 11):
            places.append(tuple(start + t * (stop - start) + side * (0.16 * flip * math.sin(3 * math.pi * t) + 0.9 * s * math.sin(math.pi * t))))
        c.path([tuple(p + 0.2 * (start - p) / 0.62), *places, tuple(q + 0.2 * (stop - q) / 0.62)], color="ink", width=0.7)
        for z in places[1:-1]:
            bead(c, z, "b", 0.065)
        for m, z in ((p, start), (q, stop)):
            for r in (0.22, 0.38, 0.54):
                bead(c, tuple(m + r * (z - m) / 0.62), "a", 0.07)
        turns[a] += 1
        turns[b] += 1
    assert turns == share
    for p in balls:
        c.circle(p, 0.66, fill=tint(ONE, 0.75), color=ONE, width=0.8, layer=BACK)
