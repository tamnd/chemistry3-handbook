"""M1, Chapter 9, fig:cop-mean-hides-the-spread. How the chains of the model pair spread at 90 percent conversion, in classes of a tenth."""

from _m1_09 import GREY, MODEL, ONE, TWO, drift, graph, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("m1-09-mean-hides-the-spread", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A bar graph of the chains by their share of A when nine tenths have reacted. The tallest bar, 38 of 100 units, stands between 0.7 and 0.8. All classes below it down to nothing have some chains. The mean of all, 0.55, is marked in a class with 11 of 100.")
def mean_hides_the_spread(c):
    page(c, FULL, 2.85)
    n = 3600
    rows = drift(0.5, *MODEL, [0.9 * (k + 0.5) / n for k in range(n)])
    count = [0] * 10
    for r in rows:
        count[min(9, int(10 * r[2]))] += 100 / n
    f = graph(c, (0, 1), (0, 50), (1.4, 1.25, 9.0, 6.1), [0, 0.2, 0.4, 0.6, 0.8, 1], [0, 10, 20, 30, 40, 50], "share of A in a chain", "of 100 units")
    for k, v in enumerate(count):
        c.polygon([f(k / 10 + 0.008, 0), f(k / 10 + 0.092, 0), f(k / 10 + 0.092, v), f(k / 10 + 0.008, v)], fill=tint(ONE, 0.55), color=ONE, width=0.9)
    mean = drift(0.5, *MODEL, [0.9])[0][3]
    c.segment(f(mean, 0), f(mean, 47), color=TWO, width=1.5, dash="dashed")
    words(c, f(mean, 0)[0] - 0.15, f(0, 44)[1], f"mean {mean:.2f}", pos="left", colour=TWO)
    lines(c, 9.4, 5.2, ("most chains are not", "like the mean"), pos="right")
    lines(c, 9.4, 3.6, ("model pair,", "nine tenths reacted"), pos="right", colour=GREY)
