"""P8, Chapter 9: thickness against salt, with one measured place."""

from _p8_09 import EDGE, FULL, REPEL, curve, figure, math, page, plot, says, words

TOP = 250                                    # mmol/L, for one mixture of two soaps


def hill(s):
    """Our own drawing of the course, in units of the top: it rises fast and falls more slowly."""
    w = 75 if s < TOP else 120
    return 0.02 + 0.98 / math.cosh((s - TOP) / w) ** 1.5


@figure("p8-09-salt-hill", size=(FULL, 2.75), kind="graph",
        alt="The thickness of a soap liquid against table salt from 0 to 500 millimoles per litre. The curve is low, rises to a top at 250 and falls "
            "again. On the left stand short rods, at the top a net of long worms, on the right worms with joints.")
def salt(c):
    page(c, FULL, 2.75)
    at = plot(c, (1.0, 1.45, 12.7, 5.5), (0, 500), (0, 1.15), (0, 100, 200, 250, 300, 400, 500), (), "table salt, mmol/L", "thickness")
    curve(c, at, hill, 0, 500, EDGE, 2.2)
    p = at(TOP, hill(TOP))
    c.segment(at(TOP, 0), p, color=REPEL, width=1.2, dash="dashed")
    c.circle(p, 0.11, color=REPEL, width=1.6, fill="white")
    words(c, p[0], p[1] + 0.42, "measured top: 250 mmol/L", colour=REPEL)
    words(c, 2.9, 3.4, ["worms get", "longer"])
    words(c, 11.0, 4.0, ["joints appear, and", "the tangle opens faster"])
    c.path([(3.7, 2.9), (4.6, 3.6)], arrow="->", width=1.2, color="muted")
    says(c, 13.2, 0.25, "drawn, only the place of the top is measured")
