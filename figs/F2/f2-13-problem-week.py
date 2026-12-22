"""F2, Chapter 13, fig:was-problem-week. The solvent waste of five days, for a problem."""

from _f2_13 import SOLVENT

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

DAYS = [("Monday", 0.4), ("Tuesday", 0.9), ("Wednesday", 0.3), ("Thursday", 1.1), ("Friday", 0.6)]


@figure("f2-13-problem-week", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Five bars for the litres of solvent waste on five days: Monday 0.4, Tuesday 0.9, Wednesday 0.3, Thursday 1.1, Friday 0.6.")
def week(c):
    f = ph.Frame(c, (0, 5), (0, 1.2))
    f.axes("", "", xticks=(), yticks=[0.2, 0.4, 0.6, 0.8, 1.0, 1.2], over=(0.1, 0.08))
    c.text(f(0.0, 1.34), "litres of solvent waste", pos="right", gap=2, size="footnotesize")
    for i, (day, litres) in enumerate(DAYS):
        c.polygon([f(i + 0.22, 0), f(i + 0.78, 0), f(i + 0.78, litres), f(i + 0.22, litres)], fill=tint(SOLVENT, 0.45), color=SOLVENT, width=0.8)
        c.text(f(i + 0.5, -0.12), day, pos="center", gap=0, size="footnotesize")
        c.text(f(i + 0.5, litres + 0.07), f"{litres:.1f}", pos="center", gap=0, size="footnotesize")
