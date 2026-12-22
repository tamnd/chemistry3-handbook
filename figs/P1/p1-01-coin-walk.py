"""P1, Chapter 1, fig:ato-coin-walk. Where 1000 simulated walkers stand after 4, 16 and 64 throws of a coin."""

import random
from collections import Counter

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

WALKERS, SEED = 1000, 1827


def places():
    """The places of all walkers after 4, 16 and 64 throws, from one run with a fixed seed."""
    rnd, at, out = random.Random(SEED), [0] * WALKERS, {}
    for k in range(1, 65):
        at = [x + rnd.choice((-1, 1)) for x in at]
        if k in (4, 16, 64):
            out[k] = Counter(at)
    return out


RUN = places()
MEAN = {k: sum(x * n for x, n in p.items()) / WALKERS for k, p in RUN.items()}
SQUARE = {k: sum(x * x * n for x, n in p.items()) / WALKERS for k, p in RUN.items()}
for k in RUN:                                    # the scatter of a mean square of 1000 walkers is about five percent
    assert abs(SQUARE[k] / k - 1) < 0.12 and abs(MEAN[k]) < 3 * (k / WALKERS) ** 0.5


@figure("p1-01-coin-walk", size=(FULL, 3.5), kind="graph",
        alt="Three rows of bars on one line of places from minus 24 to 24. After 4 throws all walkers stand between minus "
            "4 and 4. After 16 throws the heap is twice as wide, and after 64 throws four times as wide and low. A "
            "bracket marks 2, 4 and 8 steps to both sides.")
def coin_walk(c):
    u = 0.235
    for row, k in enumerate((4, 16, 64)):
        y = 6.3 - 3.1 * row
        c.segment((-27 * u, y), (27 * u, y), width=0.8)
        for x, n in RUN[k].items():
            h = 2.3 * n / max(RUN[4].values())
            c.path([((x - 0.8) * u, y), ((x + 0.8) * u, y), ((x + 0.8) * u, y + h), ((x - 0.8) * u, y + h)], closed=True,
                   fill=tint(GRAIN, 0.5), color=GRAIN, width=0.5)
        w = round(k ** 0.5) * u
        c.segment((-w, y - 0.34), (w, y - 0.34), color=MARK, width=1.8)
        c.text((w + 0.15, y - 0.36), f"{round(k ** 0.5)} steps to each side", pos="right", color=MARK)
        c.text((-27 * u - 0.2, y + 0.6), f"{k} throws", pos="left")
    for x in (-20, -10, 0, 10, 20):
        c.segment((x * u, 0.1), (x * u, -0.06), width=0.7)
        c.text((x * u, -0.75), str(x).replace("-", "\u2212"))
