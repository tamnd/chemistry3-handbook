"""E1, Chapter 10, fig:glu-chain-to-scale. One chain of polyethylene in three forms at one scale."""

import math
import random

from _e1_10 import CHAIN, page, words

from chb.figlib import FULL, figure

LONG, BALL, PIECE = 905.0, 6.9, 1.55     # nm: the stretched chain, the tight ball, and one stiff piece of the loose chain


def loose(seed):
    """A path of random turns in space with the length of the chain, seen from one side."""
    rng = random.Random(seed)
    p, pts = [0.0, 0.0, 0.0], []
    for _ in range(round(LONG / PIECE)):
        z, f = rng.uniform(-1, 1), rng.uniform(0, 2 * math.pi)
        r = math.sqrt(1 - z * z)
        p = [p[0] + PIECE * r * math.cos(f), p[1] + PIECE * r * math.sin(f), p[2] + PIECE * z]
        pts.append(tuple(p))
    return pts


def far(pts):
    """The distance between the two ends."""
    return math.dist(pts[0], pts[-1])


def size(pts, i):
    """The size of the path from one side to the other, along the axis i."""
    return max(q[i] for q in pts) - min(q[i] for q in pts)


@figure("e1-10-chain-to-scale", size=(FULL, 2.5), kind="drawing",
        alt="Above, a straight line over the whole width, 905 nm long. Below it at the same scale a small tangle, about 34 nm across, and a small dark dot, 6.9 nm wide. A frame at the right shows the "
            "tangle and the dot again, ten times larger, with a scale bar of 20 nm.")
def scale(c):
    page(c, FULL, 2.5)
    k = 13.0 / LONG                                     # cm for one nm
    c.segment((0.3, 5.35), (13.3, 5.35), color=CHAIN, width=1.2)
    words(c, 6.8, 5.75, "stretched: 905 nm")
    pts = min((loose(s) for s in range(400)), key=lambda q: abs(far(q) - 34) + 2 * abs(size(q, 0) - 34) + 2 * max(0, size(q, 1) - 22))
    assert abs(far(pts) - 34) < 5 and 31 < size(pts, 0) < 37 and size(pts, 1) < 26
    mx, my = ((max(q[i] for q in pts) + min(q[i] for q in pts)) / 2 for i in (0, 1))
    for p, s, w in (((1.6, 3.6), k, 0.3), ((9.15, 2.55), 10 * k, 0.7)):
        c.path([(p[0] + s * (a - mx), p[1] + s * (b - my)) for a, b, _ in pts], color=CHAIN, width=w)
        d = (4.6, 3.6) if s == k else (12.75, 3.95)
        c.circle(d, BALL * s / 2, color=CHAIN, width=0.3, fill=CHAIN)
    words(c, 1.6, 2.65, ["loose:", "about 34 nm"])
    words(c, 4.6, 2.65, ["a tight ball:", "6.9 nm"])
    c.rounded_rect(6.4, 0.25, 13.44, 4.75, 0.12, color="muted", width=0.8)
    words(c, 7.75, 4.4, "ten times larger")
    c.segment((6.75, 0.6), (6.75 + 200 * k, 0.6), color="ink", width=2.0)
    words(c, 6.75 + 200 * k + 0.12, 0.62, "20 nm", pos="right", gap=0)
