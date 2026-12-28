"""T3, Chapter 11, fig:fpr-common. 300 pairs of draws at the ratio 1.1, with nothing in common and with 80 percent of the variance shared."""

from _t3 import MASS, page, says, words
from _t3_11 import graph, pairs, right

from chb.figlib import figure

N = 300


@figure("t3-11-errors-in-common", size=(5.3, 3.4), kind="graph",
        alt="Two square graphs with 300 points each, the result of A to the right and of B upwards, from 0 to 2.5. An oblique line marks equal results. Left, nothing in common: a round cloud, a little more than half of it above the line. Right, four fifths of the variance in common: the points lie close to the line, about 69 of 100 above it.")
def fig(c):
    page(c, 5.3, 3.4)
    for k, (shared, name) in enumerate(((0.0, "nothing in common"), (0.8, "80\\% of the variance in common"))):
        x = 1.1 + 6.65 * k
        f = graph(c, (x, 1.95, x + 5.3, 7.25), (0, 2.5), (0, 2.5), [0, 0.5, 1, 1.5, 2, 2.5], [0, 0.5, 1, 1.5, 2, 2.5], "A", "B")
        draws = pairs(N, 1.1, shared=shared, seed=5)
        wins = sum(b > a for a, b in draws)
        assert abs(wins / N - right(1.1, shared=shared)) < 0.05, (wins, N)
        f.curve(((0, 2.5), (0, 2.5)), color="ink", width=1.0)
        for a, b in draws:
            if a < 2.5 and b < 2.5:
                f.point(a, b, color=MASS, r=1.1)
        words(c, x + 2.9, 7.95, name)
        words(c, *f(1.35, 0.22), f"B larger in {wins} of {N}", pos="center")
    says(c, 13.2, 0.4, "simulated with a middle ratio of 1.1")
