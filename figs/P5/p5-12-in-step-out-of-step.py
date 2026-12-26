"""P5, Chapter 12, fig:ftr-in-step. Two waves with three differences of the ways."""

import math

from _p5_10 import FULL, INK, Graph, W, figure, page, say, says

H = 3.0
A, B = "#1D4ED8", "#0F766E"
CASES = ((0.0, "no difference", "bright: 1"), (0.25, "a quarter of a wave", "half: 0.5"), (0.5, "half a wave", "dark: 0"))


@figure("p5-12-in-step-out-of-step", size=(FULL, H), kind="graph",
        alt="Three columns. In the first the two waves lie on one another, and their sum is twice as high. In the second one wave is a quarter of a wave late, and the sum is 1.4 times as high. In the third it is half a wave late, crest falls on trough, and the sum is a flat line.")
def draw(c):
    page(c, FULL, H)
    for k, (late, words, light) in enumerate(CASES):
        x0 = 0.4 + 4.4 * k
        a, b = Graph(c, (x0, 4.3, x0 + 3.9, 6.3), (0, 2), (-1.1, 1.1)), Graph(c, (x0, 1.0, x0 + 3.9, 3.7), (0, 2), (-2.1, 2.1))
        v = [i / 60 for i in range(121)]
        w1, w2 = [math.cos(2 * math.pi * t) for t in v], [math.cos(2 * math.pi * (t - late)) for t in v]
        assert abs((1 + math.cos(2 * math.pi * late)) / 2 - (1, 0.5, 0)[k]) < 1e-9
        a.line(list(zip(v, w1, strict=True)), A, 1.8)
        a.line(list(zip(v, w2, strict=True)), B, 1.8, "dashed")
        b.line(list(zip(v, [p + q for p, q in zip(w1, w2, strict=True)], strict=True)), INK, 2.0)
        c.segment((x0, b.y(0)), (x0 + 3.9, b.y(0)), color="#9CA3AF", width=0.5)
        say(c, x0 + 1.95, 6.9, words)
        say(c, x0 + 1.95, 0.6, light)
    say(c, 0.4, 3.95, "the sum", pos="right")
    says(c, W - 0.3, 0.15, "calculated")
