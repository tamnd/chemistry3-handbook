"""P1, Chapter 1, fig:ato-solution-floor. Simulated walkers with a floor and a weight: they thin out by equal shares."""

import random

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

UP, STEPS, WALKERS = 0.45, 1000, 10000


def places(seed=1909):
    rnd, count = random.Random(seed), {}
    for _ in range(WALKERS):
        x = 0
        for _ in range(STEPS):
            x = x + 1 if rnd.random() < UP else max(x - 1, 0)
        count[x] = count.get(x, 0) + 1
    return count


SEEN = places()
SHARE = UP / (1 - UP)                                     # 9/11 of the walkers of one step stand on the next one
LAW = [WALKERS * (1 - SHARE) * SHARE ** k for k in range(60)]
assert all(abs(SEEN.get(k, 0) - LAW[k]) < 4 * LAW[k] ** 0.5 for k in range(20))
assert sum(SEEN.get(k, 0) for k in range(4)) and 3.4 < 0.6931 / -__import__("math").log(SHARE) < 3.5


@figure("p1-01-solution-floor", size=(FULL, 2.3), kind="graph",
        alt="Simulated. Bars for 10,000 walkers on the steps 0 to 20 above the floor. The first bar has about 1800 walkers, "
            "and each bar is about 0.82 times the one before. Dots of the law lie on the tops of the bars.")
def floor(c):
    h = 4.2 / 2000
    c.segment((-0.6, 0), (12.9, 0), width=0.9)
    for k in range(21):
        n, x = SEEN.get(k, 0), 0.6 * k
        c.path([(x - 0.24, 0), (x + 0.24, 0), (x + 0.24, n * h), (x - 0.24, n * h)], closed=True, fill=tint(GRAIN, 0.55),
               color=GRAIN, width=0.6)
        c.circle((x, LAW[k] * h), 0.08, fill=MARK, color=MARK)
        if k % 5 == 0:
            c.text((x, -0.4), str(k))
    c.text((6.0, -0.95), "steps above the floor")
    c.segment((-0.6, 0), (-0.6, 2050 * h), width=0.9)
    for n in (0, 500, 1000, 1500, 2000):
        c.segment((-0.6, n * h), (-0.75, n * h), width=0.8)
        c.text((-0.85, n * h), str(n), pos="left")
    c.text((-0.3, 2000 * h), "walkers", pos="right")
