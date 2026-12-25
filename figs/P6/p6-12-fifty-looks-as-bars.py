"""P6, Chapter 12, fig:ups-fifty. Perrin's fifty looks at two layers, with pure chance."""

from _p6_12 import FULL, LOWER, MANY, SMALL, UPPER, counts, graph, mean, page, ring, words

from chb.figlib import figure


@figure("p6-12-fifty-looks-as-bars", size=(FULL, 2.7), kind="graph",
        alt="Two bar graphs for 0 to 5 grains. Lower layer: 6, 11, 12, 14, 6 and 1 looks. Upper layer: 22, 16, 7, 4, 1 and 0. Open "
        "rings for pure chance lie close to the bars; the largest miss is less than five looks.")
def f(c):
    page(c, FULL, 2.7)
    for i, (v, name) in enumerate(((LOWER, "lower layer"), (UPPER, "upper layer"))):
        g = graph(c, (1.2 + 6.5 * i, 1.35, 6.5 + 6.5 * i, 5.8), (-0.6, 5.6), (0, 25), range(6), (0, 10, 20), "grains in the window", "looks")
        counts(c, g, [v.count(n) for n in range(6)], mean(v), 50)
        words(c, 6.5 + 6.5 * i, 5.55, f"{name}, mean {mean(v):.2f}", pos="left")
    ring(c, 10.3, 4.75)
    words(c, 10.5, 4.75, "pure chance", pos="right", size=SMALL, color=MANY)
    assert [LOWER.count(n) for n in range(6)] == [6, 11, 12, 14, 6, 1] and [UPPER.count(n) for n in range(6)] == [22, 16, 7, 4, 1, 0]
