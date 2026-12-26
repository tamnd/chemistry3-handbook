"""T2, Chapter 8, fig:eqs-line-moves-with-r. Four reflux ratios and one product."""

from _t2 import MOLECULES, STILL, WATER
from _t2_08 import SUGAR, X_D, dot, line, page, square, words

from chb.figlib import FULL, figure


@figure("t2-08-line-moves-with-r", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve and four lines that all meet at 0.95 on the diagonal. For R 1, 2 and 4 they start on the left "
            "edge at 0.475, 0.317 and 0.19. When all goes back, the line lies on the diagonal.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.5, 1.4, 6.4)
    for r, k in ((1, SUGAR), (2, STILL), (4, WATER)):
        low = line(r)
        c.path([g(0, low(0)), g(X_D, X_D)], color=k, width=1.7)
    c.path([g(0, 0), g(X_D, X_D)], color="ink", width=1.7)
    dot(c, g(X_D, X_D))
    words(c, 8.7, 6.7, "left edge at", colour="mutedtext", pos="right")
    for i, (r, k) in enumerate(((1, SUGAR), (2, STILL), (4, WATER))):
        y = 6.0 - 0.75 * i
        c.segment((8.7, y), (9.3, y), color=k, width=1.8)
        words(c, 9.5, y, f"$R = {r}$: {line(r)(0):.3g}", pos="right", colour=k)
    c.segment((8.7, 3.75), (9.3, 3.75), color="ink", width=1.8)
    words(c, 9.5, 3.75, "all goes back: 0", pos="right")
    c.segment((8.7, 2.6), (9.3, 2.6), color=MOLECULES, width=1.8)
    words(c, 9.5, 2.6, r"curve, $\alpha = 2.5$", pos="right", colour=MOLECULES)
