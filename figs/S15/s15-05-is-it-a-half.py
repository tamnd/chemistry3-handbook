"""S15, Chapter 5, fig:pct-is-it-a-half. Three results of step 3 on a line with the wholes, the halves and the thirds."""

from _s15 import COUNTS, MARK, page
from _s15_05 import words

from chb.figlib import FULL, figure


@figure("s15-05-is-it-a-half", size=(FULL, 1.6), kind="graph",
        alt="A line from 1 to 2 with marks at 1, 1.33, 1.5, 1.67 and 2. Two points, 1.48 and 1.503, stand at the mark 1.5: one and a half. The point 1.9 stands at no mark: look again.")
def f(c):
    page(c, FULL, 1.6)
    X = lambda v: 1.0 + 11.3 * (v - 1)
    y = 1.35
    c.segment((X(1) - 0.4, y), (X(2) + 0.4, y), width=1.1)
    for v, h, t in ((1, 0.28, "1"), (4 / 3, 0.17, "1.33"), (1.5, 0.22, "1.5"), (5 / 3, 0.17, "1.67"), (2, 0.28, "2")):
        c.segment((X(v), y - h), (X(v), y + h), width=1.1 if h > 0.2 else 0.8)
        words(c, X(v), y - 0.55, t)
    words(c, X(1.5), 0.32, "a half")
    words(c, X(4 / 3), 0.32, "a third")
    words(c, X(5 / 3), 0.32, "two thirds")
    words(c, X(1), 0.32, "whole")
    words(c, X(2), 0.32, "whole")
    for v, colour, t, dx in ((1.48, MARK, "1.48", -0.62), (1.503, MARK, "1.503", 0.62), (1.9, COUNTS, "1.9", 0)):
        c.circle((X(v), y), 0.11, fill=colour, color="ink", width=0.5)
        c.segment((X(v), y + 0.15), (X(v) + dx, y + 0.95), color=colour, width=0.8)
        words(c, X(v) + dx, y + 1.2, t, color=colour)
    words(c, X(1.49), y + 1.72, "both are one and a half", color=MARK)
    words(c, X(1.9), y + 1.72, "at no mark: look again", color=COUNTS)
