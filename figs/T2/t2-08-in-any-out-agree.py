"""T2, Chapter 8, fig:eqs-in-any-out-agree. Three stages with equal amounts of liquid and vapour: what comes in and what goes out."""

from _t2 import GREY, MOLECULES
from _t2_08 import dot, page, square, vapour, words

from chb.figlib import FULL, figure

PAIRS = [(0.62, 0.30), (0.10, 0.68), (0.90, 0.55)]


def ends(x, y):
    """The pair on the curve with the same sum, because the liquid loses what the vapour gains."""
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if m + vapour(m) > x + y else (m, b)
    return a, vapour(a)


@figure("t2-08-in-any-out-agree", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve for alpha 2.5. Three open rings away from the curve are pairs that come in. An arrow with the "
            "slope minus one leads from each ring to a full point on the curve.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.5, 1.4, 6.4)
    for p in PAIRS:
        q = ends(*p)
        c.arrow(g(*p), g(*q), color="ink", width=1.1)
        dot(c, g(*p), ring=True)
        dot(c, g(*q))
    c.circle((9.0, 6.0), 0.085, fill="#FFFFFF", color="ink", width=1.2)
    words(c, 9.25, 5.8, ["comes in", "(invented)"], pos="right")
    dot(c, (9.0, 4.7))
    words(c, 9.25, 4.5, ["goes out:", "on the curve"], pos="right")
    c.segment((8.8, 3.4), (9.15, 3.4), color=MOLECULES, width=1.8)
    words(c, 9.25, 3.2, ["what agrees,", r"computed"], pos="right")
    c.segment((8.8, 2.2), (9.15, 2.2), color=GREY, width=0.9)
    words(c, 9.25, 2.2, "$y = x$", pos="right")
