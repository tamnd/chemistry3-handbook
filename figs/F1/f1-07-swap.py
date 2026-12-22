"""F1, Chapter 7, fig:req-swap. The half-lives 660 and 55 min in both orders: the same activity, other amounts of B."""

import math

from _f1_07 import B, C, FIELD, middle, top
from _f1_07_rod import FAST, SLOW

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

S, F = math.log(2) / SLOW, math.log(2) / FAST          # 1/min


def activity(t, p, q):
    """The changes of B in one hour, in percent of the start."""
    return 100 * 60 * q * middle(t, p, q)


assert max(abs(activity(t, S, F) - activity(t, F, S)) for t in range(0, 700, 10)) < 1e-9
assert [round(100 * middle(top(p, q), p, q), 1) for p, q in ((S, F), (F, S))] == [6.6, 79.8]


@figure("f1-07-swap", size=(FULL, 2.8), kind="graph",
        alt="Left: the activity against the time, a solid and a dashed curve that lie on each other, with the top at 215 minutes. "
            "Right: the amount of B for both orders; it reaches 80 percent of the start with the fast step first, and 6.6 percent with the slow step first.")
def swap(c):
    f = ph.Frame(c, (0, 600), (0, 6), box=(0, 0, 8.0, 6.0))
    f.axes("t", "", "min", "", xticks=(0, 200, 400, 600), yticks=(0, 2, 4, 6), over=0.3)
    c.curve(f.fn(lambda t: activity(t, S, F)), color=B, width=2.6)
    c.curve(f.fn(lambda t: activity(t, F, S)), color=C, width=1.2, dash="dashed")
    c.text((0.3, 6.4), r"changes of B in an hour (\%)", pos="right", gap=0)
    c.text((11.9, 6.4), r"amount of B (\%)", pos="right", gap=0)
    c.text(f(190, 2.6), "both orders", pos="right", gap=0)
    g = ph.Frame(c, (0, 600), (0, 100), box=(11.6, 0, 19.6, 6.0))
    g.axes("t", "", "min", "", xticks=(0, 200, 400, 600), yticks=(0, 25, 50, 75, 100), over=0.3)
    c.curve(g.fn(lambda t: 100 * middle(t, S, F)), color=B, width=1.9)
    c.curve(g.fn(lambda t: 100 * middle(t, F, S)), color=C, width=1.9)
    c.text(g(300, 88), "fast step first", pos="right", gap=0, color=C)
    c.text(g(300, 15), "slow step first", pos="right", gap=0, color=B)
