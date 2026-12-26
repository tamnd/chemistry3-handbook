"""P6, Chapter 12, fig:ups-how-sure. A thousand false samples of fifty looks each."""

from _p6_12 import FILL, FULL, LOWER, MANY, MARK, MEASURED, SMALL, UPPER, draw, graph, mean, measured, page, random, rect, sqrt, variance, words

from chb.figlib import figure


@figure("p6-12-how-sure-with-fifty", size=(FULL, 2.7), kind="graph",
        alt="A heap of bars for 1000 false samples: the variance divided by the mean, from 0.4 to 1.8, highest near 1. Two marks for "
        "the measured layers stand at 0.77 and 1.17, both inside the heap.")
def f(c):
    page(c, FULL, 2.7)
    rnd = random.Random(2)
    q = []
    for _ in range(1000):
        v = [draw(rnd, 2.12) for _ in range(50)]
        q.append(variance(v) / mean(v))
    assert abs(sqrt(variance(q)) - 0.20) < 0.01 and 0.96 < mean(q) < 1.0
    g = graph(c, (1.3, 1.35, 13.0, 5.9), (0.35, 1.85), (0, 125), [0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8], (0, 50, 100), "variance divided by mean",
              "samples")
    for i in range(30):
        a = 0.35 + 0.05 * i
        n = sum(a <= x < a + 0.05 for x in q)
        if n:
            (x0, y0), (x1, y1) = g(a, 0), g(a + 0.05, n)
            rect(c, x0, y0, x1, y1, color=MANY, fill=MANY, k=0.8, width=0.7, layer=FILL)
    for v, s, pos, d in ((LOWER, "lower layer", "left", -0.15), (UPPER, "upper layer", "right", 0.15)):
        x = variance(v) / mean(v)
        p = g(x, 118)
        c.segment(g(x, 0), p, color=MEASURED, width=1.8, layer=MARK)
        measured(c, [p])
        words(c, p[0] + d, p[1], f"{s} {x:.2f}", pos=pos)
    words(c, 12.9, 3.6, "bars: a program", pos="left", size=SMALL, color=MANY)
    words(c, 12.9, 3.15, "marks: Perrin", pos="left", size=SMALL)
