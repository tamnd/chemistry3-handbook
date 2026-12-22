"""F3, Chapter 7, fig:rep-columns-from-zero. Two yields as columns on a cut axis, as columns from zero, and as points."""

from _f3_07 import GOOD, MEAN, READ, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

YIELDS = (71, 74)                    # percent, made up
assert (YIELDS[1] - 70) / (YIELDS[0] - 70) == 4


@figure("f3-07-columns-from-zero", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three small graphs of the same two numbers, 71 and 74 percent. a, columns on an axis from 70 to 75: the second is four times as "
            "high. b, columns on an axis from 0 to 80: they look nearly equal. c, two points with bars of 1 percent on an axis from 68 to 77.")
def columns_from_zero(c):
    f = ph.Frame(c, (0, 30), (-1.6, 10.8))
    for i, (letter, lo, hi, ticks) in enumerate((("(a)", 70, 75, (70, 72, 74)), ("(b)", 0, 80, (0, 20, 40, 60, 80)), ("(c)", 68, 77, (68, 71, 74, 77)))):
        x = 2.4 + 10 * i

        def at(v, lo=lo, hi=hi):
            return 9 * (v - lo) / (hi - lo)

        c.path([f(x, 9.4), f(x, 0), f(x + 6.2, 0)], color="ink", width=0.8)
        for t in ticks:
            c.segment(tuple(f(x - 0.2, at(t))), tuple(f(x, at(t))), color="ink", width=0.7)
            c.text(f(x - 0.35, at(t)), str(t), pos="left", gap=0)
        for k, y in enumerate(YIELDS):
            u = x + 1.7 + 2.8 * k
            if i < 2:
                c.polygon([f(u - 0.8, 0), f(u + 0.8, 0), f(u + 0.8, at(y)), f(u - 0.8, at(y))], fill=tint(READ, 0.55), color=READ, width=0.9)
            else:
                c.segment(tuple(f(u, at(y - 1))), tuple(f(u, at(y + 1))), color=MEAN, width=1.5)
                c.point(f(u, at(y)), color=MEAN, r=2.8)
            c.text(f(u, -0.9), "AB"[k], pos="center")
        c.text(f(x + 3.1, 10.4), letter, pos="center", color=MEAN if i == 0 else GOOD)
