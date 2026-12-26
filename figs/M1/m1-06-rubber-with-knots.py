"""M1, Chapter 6, fig:gel-rubber-with-knots. No bridges, a few bridges, many bridges."""

import math

from _m1_06 import GREY, MARK, TWO, page, panel, words

from chb.figlib import FULL, figure


@figure("m1-06-rubber-with-knots", size=(FULL, 2.5), kind="particles",
        alt="Three panels with wavy chains that run from left to right. Left: no bridges, raw rubber. Middle: six short bridges, a rubber band. Right: thirty short bridges, a hard ball.")
def rubber_with_knots(c):
    page(c, FULL, 2.5)
    for k, (many, title, says) in enumerate([(0, "raw rubber", "soft, sticky"), (6, "rubber band", "stretches, goes back"), (32, "bowling ball", "hard")]):
        x = 0.15 + 4.45 * k
        panel(c, x, 1.25, x + 4.25, 5.75)
        ys = [1.7 + 0.6 * j for j in range(7)]

        def high(j, t, x=x):
            return ys[j] + 0.13 * math.sin(2.1 * (t - x) * (1 + 0.12 * j) + 1.7 * j)

        for j in range(7):
            c.path([(x + 0.15 + 0.06 * q, high(j, x + 0.15 + 0.06 * q)) for q in range(67)], color=GREY, width=1.4)
        spots = [(j, 0.45 + 0.68 * q + 0.3 * (j % 2)) for j in range(6) for q in range(6) if not (j % 2 and q == 5)]
        spots = {0: [], 6: [(0, 0.9), (1, 3.2), (2, 1.8), (3, 0.7), (4, 3.4), (5, 2.0)], 32: spots[:32]}[many]
        assert len(spots) == many
        for j, t in spots:
            a, b = (x + t, high(j, x + t)), (x + t, high(j + 1, x + t))
            c.segment(a, b, color=TWO, width=2.2)
            for p in (a, b):
                c.circle(p, 0.055, fill=TWO, color=TWO, width=0.4, layer=MARK)
        words(c, x + 2.12, 0.8, title)
        words(c, x + 2.12, 0.35, says, colour="mutedtext")
