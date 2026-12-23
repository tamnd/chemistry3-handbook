"""F2, Chapter 5, fig:mak-lab-routes-result. How much the two routes scatter, from random numbers with a fixed seed, and what a person who guesses can reach."""

import math
import random
import statistics

from _f2_05 import GOOD, PUSH, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RUNS, DROP, STEP = 2000, 0.08, 0.4           # one drop differs by 8 percent, one weighing by 0.4 g


def runs(seed=5):
    rng = random.Random(seed)
    one = [sum(rng.gauss(1, DROP) for _ in range(4)) / 4 for _ in range(RUNS)]
    two = [sum(rng.gauss(1, DROP) for _ in range(40)) / 40 * rng.gauss(40, STEP) / 40 * 400 / rng.gauss(400, STEP) for _ in range(RUNS)]
    return one, two


ONE, TWO = runs()
assert abs(statistics.stdev(ONE) - 0.040) < 0.002 and abs(statistics.stdev(TWO) - 0.016) < 0.001
LUCK = [math.comb(10, k) / 1024 for k in range(11)]
assert abs(sum(LUCK[8:]) - 0.0547) < 0.0001 and abs(sum(LUCK[9:]) - 0.0107) < 0.0001


def counts(values, low=84, bins=32):
    out = [0] * bins
    for v in values:
        i = math.floor(100 * v - low)
        if 0 <= i < bins:
            out[i] += 1
    return out


@figure("f2-05-lab-two-routes-result", size=(FULL, 2.9), panels=2, kind="graph",
        alt="Left: two heaps of simulated results against the strength in percent. Route 1 is a low, wide heap from 88 to 112. Route 2 is a high, narrow heap from 95 to 105. "
            "Right: bars for the chance of each number of right guesses out of ten. The highest is 25 percent at five, and the bars for nine and ten are 1 percent and less.")
def result(a, b):
    a.caption = "two routes, 2000 runs each"
    f = ph.Frame(a, (84, 116), (0, 27), box=(0, 0, 7.0, 4.6))
    f.axes("", r"\text{runs (\%)}", "", "", xticks=(90, 100, 110), yticks=(0, 10, 20))
    a.text((3.5, -0.75), "strength, \\% of the plan", pos="below")
    for values, colour in ((TWO, GOOD), (ONE, PUSH)):
        pts = []
        for i, n in enumerate(counts(values)):
            pts += [(84 + i, 100 * n / RUNS), (85 + i, 100 * n / RUNS)]
        a.path([f(x, y) for x, y in [(84, 0), *pts, (116, 0)]], color=colour, width=1.2, fill=tint(colour, 0.8) if colour == PUSH else tint(colour, 0.6))
    a.text(f(103.2, 20), "over a stock", pos="right", color=GOOD)
    a.text(f(106.5, 7), "straight", pos="right", color=PUSH)
    b.caption = "a person who only guesses"
    f = ph.Frame(b, (-0.7, 10.7), (0, 27), box=(0, 0, 7.0, 4.6))
    b.text((3.5, -0.75), "right answers of ten", pos="below")
    f.axes("", r"\text{chance (\%)}", "", "", xticks=tuple(range(11)), yticks=(0, 10, 20))
    for k, p in enumerate(LUCK):
        dark = k > 8
        b.path([f(k - 0.38, 0), f(k + 0.38, 0), f(k + 0.38, 100 * p), f(k - 0.38, 100 * p)], closed=True, width=0.8,
               color=PUSH if dark else "muted", fill=PUSH if dark else tint(PUSH, 0.8))
    b.text(f(9.5, 2.2), "1.1", pos="above", color=PUSH)
