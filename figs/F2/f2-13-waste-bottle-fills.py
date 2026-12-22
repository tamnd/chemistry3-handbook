"""F2, Chapter 13, fig:was-fills. The level in a waste bottle of 5 L, day by day, for three ways of rinsing. The numbers of ex:was-rinse-acetone."""

from _f2_01 import HOT
from _f2_13 import GOOD, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LINES = [(30, 5, HOT, 2.85, 2.5, "left"), (20, 8, "#7A3E8C", 6.1, 2.45, "right"), (10, 16, GOOD, 9.1, 1.7, "right")]
assert all(int(4000 // (24 * ml)) == days for ml, days, *_ in LINES)


@figure("f2-13-waste-bottle-fills", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the volume in a waste bottle in litres against the days. A dashed line stands at 4 litres. Three rows of steps go up to it. With 30 millilitres for each "
            "student 5 days fit under the line, with 20 millilitres 8 days, and with 10 millilitres 16 days.")
def fills(c):
    f = ph.Frame(c, (0, 17), (0, 5))
    f.axes("", "", xticks=[0, 2, 4, 6, 8, 10, 12, 14, 16], yticks=[1, 2, 3, 4, 5], over=(0.4, 0.25))
    c.text(f(0.0, 5.45), "litres in the bottle", pos="right", gap=2, size="footnotesize")
    c.text(f(8.5, -0.85), "days with a class of 24 students", pos="center", gap=0, size="footnotesize")
    c.path([f(0, 4), f(17, 4)], color=WATER, width=1.0, dash="dashed")
    c.text(f(17, 4.28), "four fifths of 5 L", pos="left", color=WATER, gap=0, size="footnotesize")
    for ml, days, colour, x, y, pos in LINES:
        pts, v = [f(0, 0)], 0.0
        for d in range(days):
            v += 0.024 * ml
            pts += [f(d, v), f(d + 1, v)]
        c.path(pts, color=colour, width=1.5)
        c.text(f(x, y), f"{ml} mL each", pos=pos, color=colour, gap=2, size="footnotesize")
