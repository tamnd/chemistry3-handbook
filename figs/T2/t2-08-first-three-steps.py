"""T2, Chapter 8, fig:eqs-first-three-steps. The first three floors from the top, between the curve and the line."""

from _t2 import GREY, MOLECULES, STILL
from _t2_08 import X_D, dot, down, graph, line, page, stairs, vapour, words

from chb.figlib import FULL, figure

TIPS = [0.6, 0.7, 0.8, 0.9, 1]


@figure("t2-08-first-three-steps", size=(FULL, 3.45), kind="graph",
        alt="The upper right part of the square from 0.6 to 1. Steps go from 0.95 on the diagonal to the left to the curve, down to "
            "the ochre line, and so on. The corners on the curve carry the numbers 1, 2 and 3 at 0.884, 0.794 and 0.687.")
def views(c):
    page(c, FULL, 3.45)
    g = graph(c, (1.5, 1.4, 7.9, 7.8), (0.6, 1), (0.6, 1), TIPS, TIPS, "$x$, share of A in the liquid", "$y$, share of A in the vapour")
    c.path([g(0.6, 0.6), g(1, 1)], color=GREY, width=0.9)
    c.path([g(0.6 + k / 100, vapour(0.6 + k / 100)) for k in range(41)], color=MOLECULES, width=1.8)
    low = line(2)
    c.path([g(0.6, low(0.6)), g(X_D, X_D)], color=STILL, width=1.8)
    floors = down(2, 3)
    stairs(c, g, floors, low, width=1.5)
    for i, (x, y) in enumerate(floors):
        dot(c, g(x, y))
        words(c, g(x, y)[0] - 0.1, g(x, y)[1] + 0.27, str(i + 1), pos="left")
    words(c, 8.5, 7.1, "floor", colour="mutedtext", pos="right")
    words(c, 10.3, 7.1, "$x$", colour="mutedtext")
    words(c, 11.9, 7.1, "$y$", colour="mutedtext")
    for i, (x, y) in enumerate(floors):
        h = 6.45 - 0.6 * i
        words(c, 8.9, h, str(i + 1))
        words(c, 10.3, h, f"{x:.3f}")
        words(c, 11.9, h, f"{y:.3f}")
    words(c, 8.5, 3.9, ["From below comes", "a vapour with 0.775."], pos="right")
    words(c, 8.5, 2.3, ["This is a part of the", "square, from 0.6 to 1."], pos="right", colour="mutedtext")
