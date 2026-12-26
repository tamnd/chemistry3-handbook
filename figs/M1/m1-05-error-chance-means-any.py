"""M1, Chapter 5, fig:flr-error-chance-means-any. The counted shares of 30, 1000 and 100,000 drawn chains beside the law."""

import random

from _m1_05 import ONE, TWO, bars, graph, num, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-05-error-chance-means-any", size=(FULL, 2.6), kind="graph",
        alt="Three bar charts of the share of the chains with 1 to 20 units, with the curve of the law. For 30 chains the bars jump far above and below the curve. For 1000 chains they are near it, and for 100,000 chains the tops lie on it.")
def any_chance(c):
    page(c, FULL, 2.6)
    dice = random.Random(21)
    for k, (n, name) in enumerate(((30, "30 chains"), (1000, "1000 chains"), (100000, r"100{,}000 chains"))):
        counts = [0] * 21
        for _ in range(n):
            x = 1
            while dice.random() < 0.9:
                x += 1
            if x <= 20:
                counts[x] += 1
        x0 = 1.0 + 4.25 * k
        f = graph(c, (0, 21), (0, 20), (x0, 1.25, x0 + 3.4, 4.9), [1, 10, 20], [0, 10, 20], "length, units", "", grid=False)
        top = max(100 * m / n for m in counts)
        assert top <= 20
        bars(c, f, [(x, 100 * counts[x] / n) for x in range(1, 21)], 0.7, tint(TWO, 0.35))
        c.path([f(x, 100 * num(0.9, x)) for x in range(1, 21)], color=ONE, width=1.8)
        words(c, x0 + 1.9, 5.5, name)
        if k == 0:
            words(c, x0 - 0.1, 6.1, "share of the chains, percent", pos="right")
