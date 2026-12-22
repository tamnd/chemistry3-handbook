"""F3, Chapter 7, fig:rep-one-more. Half the width of the range for the mean and of the range for one more reading."""

import math

from _f3_07 import RANGE, SPREAD, held

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def t95(v):
    """The factor for 95 in 100 with v free distances, by halving."""
    a, b = 1.9, 13.0
    for _ in range(40):
        m = (a + b) / 2
        a, b = (m, b) if held(m, v, 400) < 0.95 else (a, m)
    return a


NS = list(range(3, 21))
T = {n: t95(n - 1) for n in NS}
assert (round(T[3], 2), round(T[10], 2), round(T[20], 2)) == (4.30, 2.26, 2.09)
FOR_MEAN = {n: T[n] / math.sqrt(n) for n in NS}
FOR_NEXT = {n: T[n] * math.sqrt(1 + 1 / n) for n in NS}


@figure("f3-07-one-more", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Two rows of points against the number of readings, from 3 to 20. The upper row, for one more reading, falls from 5.0 to 3.0 at "
            "five readings and then slowly to 2.1, above a dashed line at 1.96. The lower row, for the mean, falls from 2.5 to 0.5 and goes on falling.")
def one_more(c):
    f = ph.Frame(c, (0, 25), (0, 5.4))
    f.axes("", "", xticks=[5, 10, 15, 20], yticks=[1, 2, 3, 4, 5], over=(0, 0.1))
    c.text(f(0, 5.95), "half width, in units of s", pos="right", gap=0)
    c.text(f(25, -1.05), "number of readings", pos="left", gap=0)
    c.path([f(2, 1.96), f(20.5, 1.96)], color="muted", width=0.8, dash="dashed")
    c.text(f(20.7, 1.72), "1.96", pos="right", gap=0, color="muted")
    for values, colour, words in ((FOR_NEXT, SPREAD, "for one more"), (FOR_MEAN, RANGE, "for the mean")):
        for n in NS:
            c.point(f(n, values[n]), color=colour, r=2.2)
        c.text(f(20.7, values[20] + (0.25 if values is FOR_NEXT else 0)), words, pos="right", gap=0, color=colour)
