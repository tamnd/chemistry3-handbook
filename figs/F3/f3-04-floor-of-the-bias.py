"""F3, Chapter 4, fig:tru-floor-of-the-bias. The typical error of a mean of N readings, with and without a bias."""

import math

from _f3_04 import MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def typical(b, s, n):
    return math.sqrt(b * b + s * s / n)


assert [round(typical(0.3, 0.1, n), 2) for n in (1, 4)] == [0.32, 0.30] and typical(0, 0.4, 4) == 0.2


@figure("f3-04-floor-of-the-bias", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes. The line of method Q falls from 0.4 for one reading to 0.04 for a hundred. The "
            "line of method P starts at 0.32 and stays at 0.30. The two cross between one and two readings.")
def floor_of_the_bias(c):
    log = math.log10
    f = ph.Frame(c, (0, 2.05), (log(0.03), log(0.5)))
    xt, yt = [1, 2, 5, 10, 20, 50, 100], [0.03, 0.05, 0.1, 0.2, 0.3, 0.5]
    f.axes("N", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[log(t) for t in yt],
           yticklabels=[str(t) for t in yt], over=(0.05, 0.02))
    c.text(f(0, log(0.62)), "typical error of the mean, g per 100 mL", pos="right", gap=0)
    grid = [k / 50 for k in range(101)]
    c.path([f(x, log(typical(0, 0.4, 10 ** x))) for x in grid], color=READ, width=1.4)
    c.path([f(x, log(typical(0.3, 0.1, 10 ** x))) for x in grid], color=MEAN, width=1.4)
    for n in (1, 2, 4, 10, 25, 100):
        c.point(f(log(n), log(typical(0, 0.4, n))), color=READ, r=2.3)
        c.point(f(log(n), log(typical(0.3, 0.1, n))), color=MEAN, r=2.3)
    c.text(f(log(12), log(0.345)), "P: small scatter, with a bias", pos="right", gap=0, color=MEAN)
    c.text(f(log(9.5), log(0.155)), "Q: large scatter, no bias", pos="right", gap=0, color=READ)
