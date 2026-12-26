"""F7, Chapter 3, fig:fbd-patterns. Four flat patterns of plus and minus, and a program that finds the turns and mirrors of each."""

import math

import numpy as np
from _f7_03 import charge, page

from chb.figlib import FULL, figure

H = math.sqrt(3) / 2
# the two steps of the net, the places of plus and of minus, the longest line that is drawn between a plus and a minus, and the scale
PATTERNS = [((1, 1), (1, -1), [(0, 0)], [(1, 0)], 1.01, 0.72),
            ((2 * H, 0), (H, 1.5), [(0, 0)], [(0, 1)], 1.01, 0.72),
            ((1.15, 0), (0, 1.75), [(0, 0)], [(0, 0.72)], 0.75, 0.72),
            ((2.7, 0), (0, 2.7), None, None, 0.75, 0.56)]
ARM = [((0.55, 0.0), -1), ((1.0, 0.5), 1)]                              # one arm of the pinwheel: a minus inside, a plus outside
QUARTER = np.array([[0, -1], [1, 0]])


def places(k):
    """The steps of the net and the places in one cell as (place, sign)."""
    a, b, plus, minus, _, _ = PATTERNS[k]
    if plus is None:
        own = [(np.linalg.matrix_power(QUARTER, n) @ np.array(p), s) for n in range(4) for p, s in ARM]
    else:
        own = [(np.array(p, float), 1) for p in plus] + [(np.array(p, float), -1) for p in minus]
    return np.array([a, b], float), own


def kept(k, g):
    """Whether g, followed by some shift, leaves pattern k as it is."""
    net, own = places(k)
    if not np.allclose(np.round(net @ g.T @ np.linalg.inv(net)), net @ g.T @ np.linalg.inv(net), atol=1e-6):
        return False
    same = lambda p, q: np.allclose((t := (p - q) @ np.linalg.inv(net)) - np.round(t), 0, atol=1e-6)
    first = own[0]
    for q, s in own:
        if s == first[1] and all(any(u == v and same(g @ p + q - g @ first[0], w) for w, v in own) for p, u in own):
            return True
    return False


def turn(deg):
    a = math.radians(deg)
    return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])


def found(k):
    """The highest order of a turn, and the number of mirrors through one point."""
    order = max(n for n in (1, 2, 3, 4, 6) if kept(k, turn(360 / n)))
    lines = sum(kept(k, turn(2 * d) @ np.diag([1.0, -1.0])) for d in range(0, 180, 15))
    return order, lines


@figure("f7-03-problem-flat-patterns", size=(FULL, 2.0), kind="particles",
        alt="Four flat patterns of blue plus and red minus. 1: a chess board, plus and minus in turn on a net of squares. 2: a honeycomb with plus and minus in turn. 3: upright pairs in rows, each with the minus above its plus. 4: small wheels on a net of squares, each with four arms bent the same way, a minus inside and a plus outside on each arm.")
def patterns(c):
    page(c, FULL, 2.0)
    assert [found(k) for k in range(4)] == [(4, 4), (3, 3), (1, 1), (4, 0)], [found(k) for k in range(4)]
    for k in range(4):
        net, own = places(k)
        assert sum(s for _, s in own) == 0
        r, long, x, y = PATTERNS[k][5], PATTERNS[k][4], 1.9 + 3.22 * k, 2.75
        middle = np.array([0, 0.5]) if k == 1 else np.array([0, 0.36]) if k == 2 else np.array([1.35, 1.35]) if k == 3 else np.zeros(2)
        half = (1.5, 1.62)
        seen = [(p + i * net[0] + j * net[1] - middle, s) for i in range(-4, 5) for j in range(-4, 5) for p, s in own]
        seen = [(p * r, s) for p, s in seen if abs(p[0] * r) < half[0] and abs(p[1] * r) < half[1]]
        if k == 3:                                                            # the middle of each wheel
            for i, j in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
                for a, b in ((0.55, 0), (0, 0.55)):
                    u, w = x + 1.35 * i * r, y + 1.35 * j * r
                    c.segment((u - a * r, w - b * r), (u + a * r, w + b * r), color="light", width=1.6)
        for p, s in seen:
            for q, t in seen:
                if s > 0 > t and np.linalg.norm(p - q) < long * r:
                    c.segment((x + p[0], y + p[1]), (x + q[0], y + q[1]), color="light", width=1.6)
        for p, s in seen:
            charge(c, (x + p[0], y + p[1]), s, 0.15 if k < 3 else 0.13)
        c.text((x, 0.5), str(k + 1), size="small")
