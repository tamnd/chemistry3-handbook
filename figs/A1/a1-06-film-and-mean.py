"""A1, Chapter 6, fig:act-film. Ten moments round one plus ion, and two hundred moments laid over each other. Simulated."""

import math

import numpy as np
from _a1_06 import MINUS, PLUS, STRUT, W, ion, moment, page

from chb.figlib import FULL, figure

REACH, K = 2.0, 0.46                     # nm, and centimetres for one nm in the ten small circles
RNG = np.random.default_rng(1)
FILM = [moment(RNG, 0.1, REACH) for _ in range(200)]
COUNTS = [(sum(q[3] < 0 for q in m), sum(q[3] > 0 for q in m)) for m in FILM]
# The answer of exr:act-ten-moments has these ten pairs, and the text the two sums.
assert COUNTS[:10] == [(1, 2), (1, 1), (2, 1), (6, 0), (3, 2), (1, 2), (4, 1), (1, 7), (4, 2), (3, 0)]


def seen(ions):
    """The places on the page, seen from the side from which the ions hide each other least."""
    p, best = np.array([q[:3] for q in ions]), (-1.0, None)
    for _ in range(4000):
        q, _r = np.linalg.qr(RNG.normal(size=(3, 3)))
        spots = K * (p @ q.T)[:, :2]
        apart = [np.hypot(*(a - b)) for i, a in enumerate(spots) for b in spots[:i]] + [1.15 * np.hypot(*a) for a in spots]
        if min(apart) > best[0]:
            best = (min(apart), spots)
    print("nearest pair on the page", round(best[0], 3))
    return [(s, q[3]) for s, q in zip(best[1], ions, strict=True)]


@figure("a1-06-film-and-mean", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Ten small circles, each with a plus ion in the middle and between two and eight ions around it, in no order. At the right two hundred such moments "
            "laid over each other: a speckled disc with more blue dots than orange ones, 447 against 346.")
def film(c):
    page(c, FULL, 2.35)
    for k, m in enumerate(FILM[:10]):
        x, y = 1.05 + 1.98 * (k % 5), 4.15 - 2.35 * (k // 5)
        c.circle((x, y), K * REACH, n=72, color="muted", width=0.7, fill="#FAFAF9")
        c.circle((x, y), 0.1, n=20, fill=PLUS, color="ink", width=0.9)
        for (a, b), z in seen(m):
            ion(c, x + a, y + b, z, 0.12, width=0.6)
        c.text((x - 0.86, y + 0.86), str(k + 1), color="mutedtext")
    x, y, k = 11.75, 3.1, 0.82
    c.circle((x, y), k * REACH, n=100, color="muted", width=0.8, fill="#FAFAF9")
    for m in FILM:
        for a, b, _z, sign in m:
            c.circle((x + k * a, y + k * b), 0.026, n=6, fill=MINUS if sign < 0 else PLUS, color=None)
    c.circle((x, y), 0.07, n=20, fill="ink", color="white", width=0.6)
    c.text((x, 5.3), STRUT + "200 moments")
    less, more = (sum(q[i] for q in COUNTS) for i in (1, 0))
    print("film: 200 moments", more, less)
    c.text((x, 1.02), STRUT + f"minus: {more}", color=MINUS)
    c.text((x, 0.57), STRUT + f"plus: {less}", color=PLUS)
    assert math.isclose(W, 13.46)
