"""T2, Chapter 8, fig:eqs-line-from-a-balance. The operating line for R = 2 and its two points."""

from _t2 import GREY, MOLECULES, STILL
from _t2_08 import X_D, dot, line, page, square, words

from chb.figlib import FULL, figure


@figure("t2-08-line-from-a-balance", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve for alpha 2.5. An ochre line goes from 0.317 on the left edge to the diagonal at 0.95, and "
            "both points are marked.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.5, 1.4, 6.4)
    low = line(2)
    assert abs(low(0) - 0.317) < 0.001
    c.path([g(0, low(0)), g(X_D, X_D)], color=STILL, width=2.0)
    dot(c, g(0, low(0)), colour=STILL)
    dot(c, g(X_D, X_D), colour=STILL)
    c.path([g(X_D, 0), g(X_D, X_D)], color=GREY, width=0.8, dash="dashed")
    words(c, 8.9, 6.9, [r"on the diagonal", r"at $x_\mathrm{D} = 0.95$"], pos="right", colour=STILL)
    words(c, 8.9, 4.9, ["the line:", "between two floors"], pos="right", colour=STILL)
    words(c, 8.9, 3.5, ["the curve:", "out of one floor"], pos="right", colour=MOLECULES)
    words(c, 8.9, 2.0, ["on the left edge", "at 0.95/3 = 0.317"], pos="right", colour=STILL)
