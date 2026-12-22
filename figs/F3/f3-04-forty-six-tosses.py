"""F3, Chapter 4, fig:tru-forty-six-tosses. The chance of each number of heads in 46 tosses."""

from math import comb

from _f3_04 import DOWN, MEAN, READ, UP

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

N = 46
CHANCE = [comb(N, k) / 2**N for k in range(N + 1)]
assert DOWN + UP == N and sum(comb(N, k) for k in range(UP + 1)) == 325374515
assert abs(2 * sum(CHANCE[DOWN:]) - 9.2e-6) < 0.05e-6
assert sum(CHANCE[13:34]) > 0.995


@figure("f3-04-forty-six-tosses", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Bars for the number of heads in 46 tosses. They are highest at 23, with a chance of 0.12, and can hardly be seen "
            "below 13 and above 33. An arrow points to 38, the number of falling pairs of the rod, where no bar can be seen.")
def forty_six_tosses(c):
    f = ph.Frame(c, (-1, 47), (0, 0.13))
    for k, p in enumerate(CHANCE):
        c.path([f(k - 0.36, 0), f(k + 0.36, 0), f(k + 0.36, p), f(k - 0.36, p)], closed=True, color=READ, fill=READ, width=0.2)
    f.axes("", "", xticks=(0, 8, 23, 38, 46), yticks=(0, 0.05, 0.1), over=(0, 0))
    c.text(f(-1, 0.142), "chance", pos="right", gap=0)
    c.text(f(23, -0.019), "heads in 46 tosses", pos="center")
    c.arrow(f(38, 0.045), f(38, 0.004), color=MEAN, width=1.2)
    c.text(f(38, 0.062), "the rod: 38 of 46", color=MEAN, pos="center")
