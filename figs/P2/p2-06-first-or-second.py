"""P2, Chapter 6, fig:fas-first-or-second. The same first half-life, two orders: the log axis tells them apart.

The still picture of interactive/first-or-second.
"""

import math

from _p2_06 import K26

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

HALF = math.log(2) / K26                               # min, 7.7 in run 26
C0, END = 10.0, 40                                     # mmol/L, a chosen start; min
ONE, TWO = "#0F6868", "#7B2D8B"


def first(t):
    return C0 * 0.5 ** (t / HALF)


def second(t):
    return C0 / (1 + t / HALF)


assert round(HALF, 1) == 7.7 and abs(second(3 * HALF) - C0 / 4) < 1e-9


@figure("p2-06-first-or-second", size=(FULL, 2.6), panels=2, aspect="auto", share=False, kind="graph",
        alt="Two graphs of a reaction of order 1 and one of order 2 with the same start and the same first half-life of "
            "7.7 minutes. Left, the concentration: both curves go through the same half, then order 1 falls faster. "
            "Right, the same on a log axis: only order 1 is a straight line.")
def first_or_second(a, b):
    ts = [0.4 * i for i in range(101)]
    for c, g, low, top, name, unit, yt, lab in (
            (a, lambda x: x, 0, 10, "c", "mmol/L", (0, 5, 10), None),
            (b, math.log, math.log(0.25), math.log(10), "c", "mmol/L", [math.log(v) for v in (0.3, 1, 3, 10)],
             ("0.3", "1", "3", "10"))):
        pl.plot_frame(c, 0, END, low, top, x="t", y=name, xunit="min", yunit=unit, xticks=(0, 10, 20, 30, 40),
                      yticks=yt, yticklabels=lab)
        for f, colour, dash in ((first, ONE, "solid"), (second, TWO, "dashed")):
            c.curve([(t, g(f(t))) for t in ts if low - 1e-9 <= g(f(t)) <= top + 1e-9], color=colour, dash=dash,
                    width=1.5)
        c.point((HALF, g(C0 / 2)), r=2.2)
    a.text((HALF, 5), f"{HALF:.1f} min", pos="above right", gap=4)
    a.text((25, second(25)), "order 2", pos="above", color=TWO, gap=4)
    a.text((17, first(17)), "order 1", pos="below left", color=ONE, gap=2)
    b.text((27, math.log(second(27))), "order 2", pos="above", color=TWO, gap=4)
    b.text((26, math.log(first(26))), "order 1", pos="below left", color=ONE, gap=2)
    a.caption, b.caption = "two curves", "log axis: one is straight"
