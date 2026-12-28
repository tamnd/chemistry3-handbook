"""T3, Chapter 11, fig:fpr-hills. 4000 draws for each of two accounts, as steps. Middles 1 and 1.5, spread 0.30 on the logarithm."""

from _t3 import MASS, page, says, words
from _t3_11 import PAPER, graph, pairs, right

from chb.figlib import figure

N, STEP = 4000, 0.1
DRAWS = pairs(N, 1.5)
WINS = sum(b > a for a, b in DRAWS)
assert abs(WINS / N - right(1.5)) < 0.02


def steps(values):
    n = [0] * 35
    for v in values:
        if v < 3.5:
            n[int(v / STEP)] += 1
    return [100 * k / N for k in n]


@figure("t3-11-two-hills", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Two hills of steps over the result from 0 to 3.5. Hill A, full line, has its top near 1 at 14 percent of the draws in one step. Hill B, dashed line, is lower and wider and has its top near 1.4. They overlap from about 0.7 to 2.")
def fig(c):
    page(c, 5.3, 3.0)
    f = graph(c, (1.5, 1.85, 12.7, 6.4), (0, 3.5), (0, 16), [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], [0, 5, 10, 15], "result, divided by the middle of A", "of 100 draws, in each step")
    for values, ink, dash in (([a for a, b in DRAWS], MASS, "solid"), ([b for a, b in DRAWS], PAPER, "dashed")):
        xs, ys = [], []
        for i, h in enumerate(steps(values)):
            xs += [i * STEP, (i + 1) * STEP]
            ys += [h, h]
        f.curve((xs, ys), color=ink, width=1.6, dash=dash)
    words(c, *f(1.28, 13.2), "A", pos="right", colour=MASS)
    words(c, *f(1.95, 8.3), "B, 1.5 times as large in the middle", pos="right", colour=PAPER)
    says(c, 13.2, 0.3, f"simulated with 4000 draws, B is larger in {100 * WINS / N:.0f} of 100 pairs")
