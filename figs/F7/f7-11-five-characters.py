"""F7, Chapter 11, fig:oct-five-characters. The diagonal of the five by five matrix for one turn from each kind."""

import numpy as np
from _f7_11 import FIVE, NAME, TURN, WARM_EDGE, d_cloud, page, paint, square, value

from chb.figlib import FULL, figure

MOVE = (("E", "E", lambda p: p), ("C3", "C_3", lambda p: (p[2], p[0], p[1])), ("C2'", "C_2'", lambda p: (p[1], p[0], -p[2])),
        ("C4", "C_4", lambda p: (-p[1], p[0], p[2])), ("C2", "C_2", lambda p: (-p[0], -p[1], p[2])))


def diagonal(back):
    """How much of each orbital the moved orbital has in it."""
    spots = np.random.default_rng(1).normal(size=(40, 3))
    a = np.array([[value(n, p) for n in FIVE] for p in spots])
    b = np.array([[value(n, back(p)) for n in FIVE] for p in spots])
    return np.diag(np.linalg.lstsq(a, b, rcond=None)[0])


@figure("f7-11-five-characters", size=(FULL, 2.9), kind="drawing",
        alt="A table with the small pictures of the five d clouds on top. For the turns E, C3, C2 prime, C4 and C2 the three clover leaves between the axes have the sums 3, 0, 1, minus 1 and minus 1. The pair on the axes has the sums 2, minus 1, 0, 0 and 2. The sums of all five are 5, minus 1, 1, minus 1 and 1.")
def table(c):
    page(c, FULL, 2.9)
    at = (1.9, 3.35, 4.8, 8.0, 9.6)
    for x, n in zip(at, FIVE, strict=True):
        paint(d_cloud(c, (28, 20, 0.62, (x, 6.55)), n, 1.0, size=None))
        c.label((x, 5.55), NAME[n], pos="center", size="small")
    for x, word, color in ((6.25, r"\mathrm{T_{2}}", TURN), (11.05, r"\mathrm{E}", WARM_EDGE), (12.6, None, "#475569")):
        square(c, (x - 0.5, 0.35), (x + 0.5, 5.15), color=color, fill="white", width=1.0)
        if word:
            c.label((x, 5.55), word, pos="center", color=color)
        else:
            c.text((x, 5.55), "all five", size="small")
    for k, (_, name, back) in enumerate(MOVE):
        y = 4.65 - 0.95 * k
        d = [round(float(q), 6) + 0.0 for q in diagonal(back)]
        c.label((0.55, y), name, pos="center", color=TURN)
        for x, q in zip(at, d, strict=True):
            c.label((x, y), r"-\tfrac12" if q == -0.5 else f"{q:.0f}", pos="center")
        for x, part in ((6.25, d[:3]), (11.05, d[3:]), (12.6, d)):
            c.label((x, y), f"{sum(part):.0f}", pos="center")
