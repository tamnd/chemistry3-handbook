"""F3, Chapter 7, fig:rep-problem-name-the-bar. Nine readings and three bars around their mean: range, s and u, without a name."""

from _f3_07 import READ, T95, deviation, mean, ruler

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

V = [22.6, 23.3, 23.7, 23.9, 24.1, 24.2, 24.5, 24.9, 25.7]
M, S = mean(V), deviation(V)
BARS = [("(a)", T95[8] * S / 3), ("(b)", S), ("(c)", S / 3)]
assert BARS[2][1] < BARS[0][1] < BARS[1][1]


@figure("f3-07-problem-name-the-bar", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Nine dots on a line between 22.6 and 25.7. Below them are three horizontal bars with the same middle, marked (a), (b) and (c). "
            "Bar (b) is the longest, bar (a) is a little shorter, and bar (c) is about a third of (b).")
def name_the_bar(c):
    f = ph.Frame(c, (22, 26.4), (0, 5))
    ruler(c, f, [22, 23, 24, 25, 26])
    c.text(f(26.4, -0.95), "reading in mg", pos="left", gap=0, size="footnotesize")
    for x in V:
        c.point(f(x, 4.4), color=READ, r=2.4)
    for y, (name, w) in zip((3.2, 2.1, 1.0), BARS):
        c.segment(tuple(f(M - w, y)), tuple(f(M + w, y)), color="ink", width=2.0)
        c.point(f(M, y), color="ink", r=2.4)
        c.text(f(22.1, y), name, pos="right", gap=0)
