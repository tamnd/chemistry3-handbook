"""A3, Chapter 11: sodium error."""

from _a3_11 import (
    DISTURB,
    GREY,
    WRONG,
    Graph,
    lines,
    many,
    page,
    ring,
    with_rival,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-sodium-error", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The pH that is read against the true pH from 8 to 14. The line for a solution without sodium is dashed and straight. "
            "The line with one mole of sodium in a litre leaves it above pH 11 and comes to rest near 12. A mark at pH 13 shows a "
            "reading of 11.96.")
def sodium_error(c):
    page(c, FULL, 2.8)
    g = Graph(c, (8, 14), (8, 14), (1.5, 1.3, 7.0, 4.9), [8, 9, 10, 11, 12, 13, 14], [8, 10, 12, 14], "true pH", "pH on the screen")
    c.segment(g(8, 8), g(14, 14), color=GREY, width=1.2, dash="dashed")
    c.path([g(p, v) for p, v in many(lambda p: with_rival(p, 1e-12, 1), 8, 14, 200)], color=DISTURB, width=1.9)
    v = with_rival(13, 1e-12, 1)
    c.segment(g(13, 13), g(13, v), color=WRONG, width=1.3)
    ring(c, *g(13, v), 0.14)
    words(c, 9.0, g(13, 13.6)[1], "without sodium", GREY, "right")
    words(c, 9.0, g(13, v)[1], "with 1 mol/L of sodium", DISTURB, "right")
    lines(c, 9.0, 3.4, ["At pH 13.00 the screen", f"shows {v:.2f}."], pos="right")
