"""F3, Chapter 7, fig:rep-factor-of-student. The factor for 95 in 100 against the number of readings."""

from _f3_07 import RANGE, T95

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

POINTS = {v + 1: T95[v] for v in (*range(1, 11), 14, 19)}


@figure("f3-07-factor-of-student", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="Dots for the factor against the number of readings from 2 to 20. It is 12.7 for two readings, 4.3 for three, 3.2 for four, "
            "2.8 for five, 2.3 for ten and 2.1 for twenty. A dashed line at 1.96 is the floor.")
def factor_of_student(c):
    f = ph.Frame(c, (1, 21), (0, 13.5))
    f.axes("", "", xticks=[2, 3, 4, 5, 6, 8, 10, 15, 20], yticks=[0, 2, 4, 6, 8, 10, 12], over=(0.1, 0.1))
    c.path([f(1, 1.96), f(21, 1.96)], color="muted", width=0.8, dash="dashed")
    c.path([f(n, t) for n, t in POINTS.items()], color=RANGE, width=0.7)
    for n, t in POINTS.items():
        c.point(f(n, t), color=RANGE, r=2.6)
    for n, words in ((2, "12.71"), (3, "4.30"), (4, "3.18"), (10, "2.26")):
        c.text(f(n, POINTS[n]), words, pos="right" if n == 2 else "above right", gap=5, color=RANGE)
    c.text(f(21, 1.96), "1.96", pos="below left", gap=3, color="muted")
    c.text(f(1, 14.6), "factor for 95 in 100", pos="right", gap=0)
    c.text(f(21, -2.6), "number of readings N", pos="left", gap=0)
