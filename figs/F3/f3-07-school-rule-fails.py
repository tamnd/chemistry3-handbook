"""F3, Chapter 7, fig:rep-school-rule-fails. What two significant digits promise, and the tile of 9.9 cm by 10.1 cm."""

import math

from _f3_07 import GOOD, MEAN, RANGE, READ, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

AREA, DOUBT = 9.9 * 10.1, math.hypot(9.9 * 0.1, 10.1 * 0.1)
assert round(AREA, 2) == 99.99 and round(DOUBT, 2) == 1.41
# The numbers with two significant digits in the picture: each whole number up to 100, and then each ten.
MARKS = [n for n in range(85, 116) if float(f"{n:.1e}") == n]
assert MARKS == [*range(85, 101), 110]


@figure("f3-07-school-rule-fails", size=(FULL, 2.5), aspect="auto", panels=2, cols=2, kind="graph",
        alt="Two pictures. In the first, the step of the last digit as a part of the number falls from 10 percent for 10 to 1 percent "
            "for 99. In the second, a line of areas from 85 to 115 square centimetres has a narrow bar from 98.6 to 101.4, and the "
            "marks of the rule from school stand at each whole number up to 100, and the next one stands at 110.")
def school_rule_fails(cs):
    a, b = cs
    f = ph.Frame(a, (10, 100), (0, 11))
    f.axes("", "", xticks=[10, 25, 50, 75, 99], xticklabels=["1.0", "2.5", "5.0", "7.5", "9.9"], yticks=[0, 5, 10], over=(1, 0.3), xat=0,
           yat=10)
    a.path([f(n, 100 / n) for n in range(10, 100)], color=READ, width=1.4)
    a.text(f(10, 12.2), "one step, in percent of the number", pos="right", gap=0)
    for n, word in ((11, "1.1"), (99, "9.9")):
        a.point(f(n, 100 / n), color=MEAN, r=2.6)
        a.text(f(n, 100 / n), f"{word}: {100 / n:.0f}", pos="right" if n == 11 else "above", gap=5, color=MEAN)
    a.text(f(100, -2.6), "number with two digits", pos="left", gap=0)
    g = ph.Frame(b, (84, 116), (0, 11))
    ruler(b, g, [85, 90, 95, 100, 105, 110, 115])
    b.text(g(84, 12.2), "area of the tile", pos="right", gap=0)
    for x in MARKS:
        b.segment(tuple(g(x, 0)), tuple(g(x, 4.0)), color=RANGE, width=1.3)
    b.text(g(84.5, 5.0), "marks of the rule from school", pos="right", gap=0, color=RANGE)
    b.segment(tuple(g(AREA - DOUBT, 8.0)), tuple(g(AREA + DOUBT, 8.0)), color=GOOD, width=2.2)
    for e in (-DOUBT, DOUBT):
        b.segment(tuple(g(AREA + e, 7.5)), tuple(g(AREA + e, 8.5)), color=GOOD, width=1.2)
    b.point(g(AREA, 8.0), color=GOOD, r=2.4)
    b.text(g(102.6, 8.0), "100.0 ± 1.4", pos="right", gap=0, color=GOOD)
    b.text(g(116, -2.6), "square centimetres", pos="left", gap=0)
