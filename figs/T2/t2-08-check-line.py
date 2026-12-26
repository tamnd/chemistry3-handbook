"""T2, Chapter 8, fig:eqs-check-line. Three operating lines for a question."""

from _t2 import STILL
from _t2_08 import X_D, dot, line, page, square, words

from chb.figlib import FULL, figure


@figure("t2-08-check-line", size=(FULL, 3.2), kind="graph",
        alt="The square with the curve and three straight lines a, b and c that meet at 0.95 on the diagonal. On the left edge b "
            "starts lowest, a in the middle and c highest.")
def views(c):
    page(c, FULL, 3.2)
    g = square(c, 2.6, 1.4, 5.8)
    for r, n in ((3, "a"), (10, "b"), (1, "c")):
        low = line(r)
        c.path([g(0, low(0)), g(X_D, X_D)], color=STILL, width=1.7)
        words(c, *g(0.03, low(0.03) + 0.05), n)
    dot(c, g(X_D, X_D), colour=STILL)
    words(c, 9.0, g(1, X_D)[1], r"$x_\mathrm{D} = 0.95$", pos="right", colour=STILL)
