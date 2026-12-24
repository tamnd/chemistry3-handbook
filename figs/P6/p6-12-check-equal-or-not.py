"""P6, Chapter 12, fig:ups-check-equal. Three counts with the mean 4: one too calm, one by chance, one too wild."""

from _p6_12 import FULL, counts, graph, page, words

from chb.figlib import figure


@figure("p6-12-check-equal-or-not", size=(FULL, 2.7), kind="graph",
        alt="Three bar graphs A, B and C with the mean 4. A is narrow, between 1 and 8, and higher than the rings of pure chance. B "
        "follows the rings. C is wide and low and reaches from 0 to 13.")
def f(c):
    page(c, FULL, 2.7)
    A = [1, 9, 43, 96, 111, 85, 39, 14, 2]
    B = [10, 27, 57, 80, 77, 61, 44, 25, 10, 4, 3, 2]
    C = [34, 56, 58, 54, 51, 37, 34, 23, 18, 13, 8, 5, 4, 5]
    for i, (name, v) in enumerate((("A", A), ("B", B), ("C", C))):
        x = 0.95 + 4.3 * i
        t = sum(v)
        m = sum(n * k for n, k in enumerate(v)) / t
        var = sum((n - m) ** 2 * k for n, k in enumerate(v)) / t
        assert t == 400 and f"{m:.1f}" == "4.0" and f"{var:.1f}" == ("1.9", "4.1", "8.8")[i]
        g = graph(c, (x, 1.35, x + 3.6, 5.8), (-0.8, 13.8), (0, 120), (0, 4, 8, 12), (0, 50, 100), "count", "looks")
        counts(c, g, v + [0] * (14 - len(v)), 4, 400, wide=0.8)
        words(c, x + 3.4, 5.4, name, pos="left")
