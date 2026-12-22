"""F3, Chapter 4, fig:tru-opening. Fifty spots, each analysed two times: 38 lines go down."""

from _f3_04 import BAR, FIRST, LATER, READ, SECOND, percent

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

BARS = sorted(set(BAR))
assert BARS == [1, 5, 20, 50, 85]


@figure("f3-04-opening", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Fifty short vertical lines in five groups, one group for each bar of the rod. Each line leads from a full dot, "
            "the first result, to an open dot, the second. Blue lines go down and brown ones go up. Most lines are blue: "
            "38 go down, 8 go up, and 4 spots have only one dot because both results are equal.")
def opening(c):
    f = ph.Frame(c, (0, 58), (60, 84))
    c.path([f(0, 84), f(0, 60), f(58, 60)], width=0.5)
    for k in range(60, 85, 4):
        c.path([f(0, k), f(58, k)], color="light", width=0.4, layer=BACK)
        c.label(f(0, k), percent(k), pos="left", size="footnotesize", tick=True)
    c.text(f(0, 85.6), "magnesium found, in percent", pos="right", gap=0)
    for i, (bar, a, b) in enumerate(zip(BAR, FIRST, SECOND, strict=True)):
        x = 1.4 + i + 1.4 * BARS.index(bar)
        colour = READ if a >= b else LATER
        if a != b:
            c.arrow(f(x, a), f(x, b), color=colour, width=1.3)
        c.point(f(x, a), color=colour, r=1.9)
    for g, bar in enumerate(BARS):
        c.text(f(1.4 + 4.5 + 11.4 * g, 58.4), f"bar {bar}")
    c.text(f(57.5, 82.6), "38 go down", pos="left", gap=0, color=READ)
    c.text(f(57.5, 80.9), "8 go up", pos="left", gap=0, color=LATER)
