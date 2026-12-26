"""O3, Chapter 7, fig:ham-price. Noise fitted with one to eight lists of random numbers: the mean and the middle half of 2,000 games."""

import numpy as np
from _o3_07 import FULL, GREY, dot, figure, graph, page, say


def games(points=9, times=2000, seed=7):
    rng = np.random.default_rng(seed)
    out = np.zeros((times, points - 1))
    for t in range(times):
        y = rng.normal(size=points)
        lists = rng.normal(size=(points, points - 1))
        for k in range(1, points):
            a = np.column_stack([np.ones(points), lists[:, :k]])
            rest = y - a @ np.linalg.lstsq(a, y, rcond=None)[0]
            out[t, k - 1] = 1 - rest @ rest / ((y - y.mean()) ** 2).sum()
    return out


GAME = games()
MEAN = GAME.mean(axis=0)
assert all(abs(m - (k + 1) / 8) < 0.01 for k, m in enumerate(MEAN))


@figure("o3-07-price-of-a-parameter", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph of R squared against the number of random lists from 1 to 8. The mean of 2,000 games climbs in equal steps of one eighth, "
            "from 0.125 with one list to 1 with eight. A bar at each point shows where the middle half of the games lies.")
def price(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.3, 1.1, 8.6, 6.3), (0, 8.5), (0, 1.05), "number of random lists", "$R^2$", [1, 2, 3, 4, 5, 6, 7, 8], [0, 0.5, 1], xd=0)
    c.segment(tuple(f(0, 0)), tuple(f(8, 1)), color="accent", width=1.0, dash="dashed")
    low, high = np.percentile(GAME, [25, 75], axis=0)
    for k in range(8):
        a, b = f(k + 1, low[k]), f(k + 1, high[k])
        c.segment(tuple(a), tuple(b), color=GREY, width=4.0)
        dot(c, f, k + 1, MEAN[k], r=0.1)
    say(c, 9.0, 5.7, "nine points of noise", "ink", "right")
    say(c, 9.0, 4.9, "point: mean of 2,000", "mutedtext", "right")
    say(c, 9.0, 4.45, "games", "mutedtext", "right")
    say(c, 9.0, 3.75, "bar: the middle half", "mutedtext", "right")
    say(c, 9.0, 3.3, "of the games", "mutedtext", "right")
    say(c, 9.0, 2.5, "dashed: one eighth", "accent", "right")
    say(c, 9.0, 2.05, "for each list", "accent", "right")
