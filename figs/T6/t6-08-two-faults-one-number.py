"""T6, Chapter 8, Section 4. A dead fifth and a short path of one ninth: one conversion, two curves."""

import math

from _t6 import GREY, REAL, curve, page, plot, says, under, words
from _t6_08 import FULL, figure, pieces_x, same

H = 2.9
same(pieces_x(0, 0.2), 0.615, 3)
same(pieces_x(1 / 9, 0), 0.615, 3)


@figure("t6-08-two-faults-one-number", size=(FULL, H), kind="graph",
        alt="Two graphs of E, each with the dashed curve of an ideal tank. Left: a dead fifth of the volume. The curve starts at 1.25 and falls faster than the ideal tank. Right: a ninth of the stream goes past. There is a needle at zero, and the rest starts at 0.79 and falls more slowly. Under both stands X equal to 0.615.")
def way(c):
    page(c, FULL, H)
    for x0, head, a, b, past in ((1.0, "a dead fifth", 1 / 0.8, 1 / 0.8, 0), (7.85, "a short path for one ninth", (8 / 9) ** 2, 8 / 9, 1 / 9)):
        at = plot(c, (x0, 2.35, x0 + 5.0, 5.4), (0, 3), (0, 1.45), (0, 1, 2, 3), (0, 0.5, 1), "time in units of $\\tau$", "$\\tau E$")
        f = lambda x, a=a, b=b: a * math.exp(-b * x)  # noqa: E731
        under(c, at, f, 0, 3, REAL, share=0.82)
        curve(c, at, f, 0, 3, REAL, width=2.2)
        curve(c, at, lambda x: math.exp(-x), 0, 3, GREY, width=1.3, dash="dashed")
        if past:
            c.segment(at(0.025, 0), at(0.025, 1.45), color=REAL, width=4.0)
            words(c, x0 + 0.35, 5.2, r"needle: $\frac{1}{9}$ at once", pos="right", colour="mutedtext")
        words(c, x0 + 2.9, 6.75, head)
        words(c, x0 + 3.6, 4.2, "$X = 0.615$")
    says(c, 13.3, 0.4, "computed for two chances; dashed: the ideal tank, with $X = 0.667$")
