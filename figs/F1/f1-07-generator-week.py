"""F1, Chapter 7, fig:req-generator-week. The activity in a column over a week, washed empty each morning."""

import math

from _f1_07 import A, B, BRANCH, K1, K2, middle

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun", "Mon")


def mother(t):
    return 100 * math.exp(-K1 * t)


def daughter(day, h):
    """The activity of the technetium h hours after the wash of this day, in percent of the molybdenum on Monday."""
    return mother(24 * day) * BRANCH * K2 / K1 * middle(h, K1, K2)


assert [round(mother(24 * d)) for d in range(1, 8)] == [78, 60, 47, 36, 28, 22, 17]
assert [round(daughter(d, 24)) for d in range(7)] == [69, 53, 42, 32, 25, 20, 15]


@figure("f1-07-generator-week", size=(FULL, 3.0), kind="graph",
        alt="A week from Monday to Monday. The activity of the molybdenum falls smoothly from 100 to 17. The technetium makes seven arches: it "
            "rises each day from zero, reaches 69, 53, 42, 32, 25, 20 and 15 at the next wash, and drops to zero.")
def generator_week(c):
    f = ph.Frame(c, (0, 7), (0, 108), box=(0, 0, 18.4, 7.4))
    f.axes("", "", "", "", xticks=tuple(range(8)), xticklabels=("",) * 8, yticks=(0, 25, 50, 75, 100), over=0.25)
    for d, name in enumerate(DAYS):
        c.text((f(d, 0)[0], -0.65), name)
    c.text((0.4, 7.9), "activity, percent of the molybdenum on Monday", pos="right", gap=0)
    c.curve(f.fn(lambda x: mother(24 * x)), color=A, width=1.7)
    for d in range(7):
        pts = [f(d + h / 24, daughter(d, h)) for h in [0.5 * i for i in range(49)]]
        c.path([*pts, f(d + 1, 0)], color=B, width=1.6)
        c.points([pts[-1]], color=B, r=2.6)
        c.text((f(d + 1, 0)[0] - 0.2, pts[-1][1] - 0.45), f"{daughter(d, 24):.0f}", pos="left", gap=0, color=B, size="footnotesize")
    c.text(f(1.6, 76), "molybdenum", pos="right", gap=0, color=A)
    c.text(f(0.54, 9), "technetium", color=B, size="footnotesize")
    c.view(-1.1, 19.6, -1.1, 8.4)
