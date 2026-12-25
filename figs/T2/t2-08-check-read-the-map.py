"""T2, Chapter 8, fig:eqs-check-read-the-map. Three pairs for a question."""

from _t2 import MOLECULES
from _t2_08 import dot, page, square, vapour, words

from chb.figlib import FULL, figure


@figure("t2-08-check-read-the-map", size=(FULL, 3.2), kind="graph",
        alt="The square with the curve for alpha 4. The point P lies on the curve at 0.2 and 0.5, the point Q lies above the curve, "
            "and the point R lies between the curve and the diagonal.")
def views(c):
    page(c, FULL, 3.2)
    g = square(c, 2.6, 1.4, 5.8, alpha=4)
    for p, n, pos in (((0.2, vapour(0.2, 4)), "P", "left"), ((0.4, 0.93), "Q", "left"), ((0.6, 0.72), "R", "right")):
        dot(c, g(*p))
        words(c, g(*p)[0] + (-0.2 if pos == "left" else 0.2), g(*p)[1], n, pos=pos)
    c.segment((9.2, 5.6), (9.8, 5.6), color=MOLECULES, width=1.8)
    words(c, 10.0, 5.6, r"$\alpha = 4$", pos="right")
    words(c, 9.2, 4.6, ["three invented pairs"], pos="right", colour="mutedtext")
