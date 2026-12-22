"""F3, Chapter 4, fig:tru-two-clocks. The errors of a late clock and of a clock that jumps."""

from _f3_04 import MEAN, READ, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

HOURS = [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
JUMPS = [4, -3, 5, -5, 1, -4, 5, 2, -5, 3, -4, 1]                 # minutes, made up, with the sum zero
LATE = -10
assert len(JUMPS) == len(HOURS) and mean(JUMPS) == 0 and max(map(abs, JUMPS)) == 5


@figure("f3-04-two-clocks", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="A graph of the error of two clocks from 7 to 18 hours. The dots of the late clock stand in a straight row at minus "
            "ten minutes. The dots of the jumping clock are thrown between minus five and plus five minutes round the "
            "line of the right time.")
def two_clocks(c):
    f = ph.Frame(c, (6, 21.5), (-13, 8))
    f.axes("", "", xticks=[8, 10, 12, 14, 16, 18], yticks=[-10, -5, 0, 5], yticklabels=["-10", "-5", "0", "+5"], grid=False,
           over=(0.2, 0.3))
    c.path([f(6, 0), f(18.6, 0)], width=0.8, dash="dashed")
    c.text(f(6, 9.9), "error of the clock, in minutes", pos="right", gap=0)
    c.text(f(12.3, -17.4), "hour of the day", pos="center", gap=0)
    for h, e in zip(HOURS, JUMPS, strict=True):
        c.point(f(h, e), color=READ, r=2.3)
        c.point(f(h, LATE), color=MEAN, r=2.3)
    c.text(f(18.8, 0), "right time", pos="right", gap=0)
    c.text(f(18.8, 3.6), "jumps", pos="right", gap=0, color=READ)
    c.text(f(18.8, LATE), "always late", pos="right", gap=0, color=MEAN)
