"""M1, Chapter 5, fig:flr-problem-which-is-which. The two shares for two conversions, without names."""

from _m1_05 import ONE, TWO, graph, num, page, share, words

from chb.figlib import FULL, figure


@figure("m1-05-problem-which-is-which", size=(FULL, 3.0), kind="graph",
        alt="Four curves of a share in percent against the length from 0 to 150 units. Curve a starts at 5 percent and falls fast. Curve b starts near zero and has its top of 1.9 percent at 20 units. Curve c starts at 2 percent and falls slowly. Curve d starts near zero and has its top of 0.74 percent at 50 units.")
def four(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 150), (0, 5), (1.2, 1.25, 12.6, 6.7), range(0, 151, 10), range(6), "length, units", "share, percent")
    for name, law, p, colour, dash, x, y in (("a", num, 0.95, ONE, "solid", 10, 3.7), ("b", share, 0.95, TWO, "solid", 26, 2.12), ("c", num, 0.98, ONE, "dashed", 2.5, 2.35), ("d", share, 0.98, TWO, "dashed", 82, 0.88)):
        c.path([f(k, 100 * law(p, k)) for k in range(1, 151)], color=colour, width=1.8, dash=dash)
        words(c, *f(x, y), name, colour=colour)
