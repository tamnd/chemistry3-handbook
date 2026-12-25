"""P6, Chapter 12, fig:ups-look-again. The still pictures of the moving figure: the first 5, 20 and 50 looks at the lower layer."""

from _p6_12 import FULL, LOWER, MANY, SMALL, counts, graph, mean, page, variance, words

from chb.figlib import figure


@figure("p6-12-look-again", size=(FULL, 2.9), kind="graph",
        alt="Three bar graphs for the first 5, the first 20 and all 50 looks at the lower layer. The means are 2.00, 2.45 and 2.12, "
        "the variances 1.20, 1.75 and 1.63.")
def f(c):
    page(c, FULL, 2.9)
    for i, m in enumerate((5, 20, 50)):
        v = LOWER[:m]
        x = 0.9 + 4.45 * i
        top = 1.25 * max(v.count(n) for n in range(6))
        g = graph(c, (x, 2.6, x + 3.5, 6.2), (-0.6, 5.6), (0, top), range(6), ((0, 1, 2), (0, 5), (0, 5, 10, 15))[i], "", "")
        counts(c, g, [v.count(n) for n in range(6)], mean(v), m)
        words(c, x + 1.75, 6.75, f"{m} looks")
        words(c, x + 1.75, 1.5, f"mean {mean(v):.2f}")
        words(c, x + 1.75, 0.95, f"variance {variance(v):.2f}")
    words(c, 0.4 + 6.3, 0.35, "rings: pure chance with the same mean", size=SMALL, color=MANY)
