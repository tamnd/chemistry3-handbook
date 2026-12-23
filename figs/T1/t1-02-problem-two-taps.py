"""T1, Chapter 2, the problem of the two jugs. A: 0 to 10 L in 100 s. B: 3 L at the start, 7 L at 80 s, then flat."""

from _t1 import SUGAR, WATER, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.7


def a(t):
    return 0.10 * t


def b(t):
    return min(3 + 0.05 * t, 7.0)


assert a(100) == 10 and b(80) == 7 and abs(a(60) - b(60)) < 1e-12


@figure("t1-02-problem-two-taps", size=(FULL, H), kind="graph",
        alt="The water in two jugs in litres against the time in seconds, from 0 to 100. Line A starts at zero and climbs straight to 10 litres at 100 seconds. Line B starts at 3 litres, climbs straight to 7 litres at 80 seconds and stays there. The lines cross at 60 seconds and 6 litres.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 106), (0, 11), box=(1.6, 1.2, 11.2, 6.1))
    f.axes("time", "water in the jug", "s", "L", xticks=range(0, 101, 20), yticks=range(0, 11, 2))
    c.path([f(0, a(0)), f(100, a(100))], color=WATER, width=1.6)
    c.path([f(0, 3), f(80, 7), f(100, 7)], color=SUGAR, width=1.6)
    words(c, *f(102, 10), "A", pos="right", colour=WATER, size="large")
    words(c, *f(102, 7), "B", pos="right", colour=SUGAR, size="large")
