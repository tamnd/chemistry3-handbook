"""F1, Chapter 12, fig:apx-from-both-sides. The steps jump around the true value, at three concentrations."""

from _f1_12 import EXACT, MORE, SHORT
from _f1_12c import KA, exact, split, steps

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CASES = ((0.001, "0.001 mol/L"), (0.0001, "0.0001 mol/L"), (0.00003, "0.00003 mol/L"))
assert [round(100 * split(KA, c)) for c, _ in CASES] == [12, 34, 52]


@figure("f1-12-from-both-sides", size=(FULL, 2.4), kind="graph",
        alt="Three graphs of the value of each step from 0 to 6, divided by the true value. With 12 percent split it starts at 1.07 and is at 1 after "
            "one step. With 34 percent split it goes 1.23, 0.94, 1.02 and settles. With 52 percent split it goes 1.45, 0.71, 1.15, 0.91 and still "
            "jumps at the end.")
def from_both_sides(c):
    for k, (conc, words) in enumerate(CASES):
        x = 7.9 * k
        f = ph.Frame(c, (0, 6.3), (0.6, 1.5), box=(x, 0, x + 5.6, 6.6))
        f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0.6, 0.8, 1, 1.2, 1.4), over=0.25)
        c.segment(f(0, 1), f(6.3, 1), color=EXACT, width=1.4, dash="dashed")
        h = exact(KA, conc)
        dots = [f(n, v / h) for n, v in enumerate(steps(KA, conc, 6))]
        c.polyline(dots, color="muted", width=1.0)
        for n, p in enumerate(dots):
            c.points([p], color=SHORT if n % 2 == 0 else MORE, r=2.8)
        c.text((x + 0.2, 8.0), words, pos="right", gap=0)
        c.text((x + 0.2, 7.1), f"{100 * h / conc:.0f} \\% split", pos="right", gap=0, color=EXACT)
        c.text((x + 2.8, -1.45), "step", pos="center")
