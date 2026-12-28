"""E3, Chapter 11, fig:hur-share. The share of a weak acid that is not split. Computed."""

from _e3_11 import COMPUTED, FULL, SUGAR, dashed, dot, figure, graph, lines, page


@figure("e3-11-share-not-split", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The share that is not split in percent against the pH from 2 to 8. Two curves fall from near 100 to near 0 like steps with "
            "round edges. Benzoic acid passes one half at pH 4.20, sorbic and acetic acid at pH 4.76.")
def share(c):
    page(c, FULL, 2.7)
    f = graph(c, (2, 8), (0, 100), (1.3, 1.3, 10.6, 5.9), [2, 3, 4, 5, 6, 7, 8], [0, 25, 50, 75, 100], "pH", "not split, in percent")
    xs = [2 + 0.05 * k for k in range(121)]
    dashed(c, f.P((2, 50)), f.P((4.76, 50)))
    for pk, color in ((4.20, SUGAR), (4.76, COMPUTED)):
        f.trace(xs, [100 / (1 + 10 ** (x - pk)) for x in xs], color, 2.0)
        dashed(c, f.P((pk, 50)), f.P((pk, 0)), color)
        dot(c, f.P((pk, 50)), color=color)
    lines(c, *f.P((2.95, 24)), ["benzoic acid,", "half at 4.20"], color=SUGAR)
    lines(c, *f.P((6.25, 66)), ["sorbic and acetic acid,", "half at 4.76"], color=COMPUTED)
