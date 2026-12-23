"""A1, Chapter 13, fig:ubg-answer-two. The two differences with bars of their own, against zero."""

import math

from _a1_13 import RIGHT, STRUT, WRONG, W, graph, page, whisker
from chb.figlib import FULL, figure

H = 1.7
ROWS = ((2, "A and B", 9, 2 * math.hypot(4, 3), RIGHT), (1, "A and C", 12, 2 * math.hypot(4, 2), WRONG))
assert [f"{r[3]:.1f}" for r in ROWS] == ["10.0", "8.9"]


@figure("a1-13-answer-two-laboratories", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two bars on an axis of differences in milligrams, with a dashed line at zero. A and B: 9 plus or minus 10, the bar holds zero. A and C: 12 plus or minus 9, the bar ends before zero.")
def differences(c):
    page(c, FULL, H)
    f = graph(c, (-4, 24), (0, 3), (2.3, 1.15, W - 0.4, 3.75), "difference in mg", "", range(-4, 25, 4), [1, 2], None, [r"\text{A and C}", r"\text{A and B}"])
    c.segment(f(0, 0), f(0, 3), color="ink", width=1.4, dash="dashed")
    c.text(f(0, 3), STRUT + "the same", pos="above")
    for y, _, m, u, colour in ROWS:
        whisker(c, f(m - u, y), f(m + u, y), colour, 2.8, 0.17)
        c.text(f(m, y), STRUT + rf"{m} $\pm$ {u:.0f}", pos="above", gap=6)
