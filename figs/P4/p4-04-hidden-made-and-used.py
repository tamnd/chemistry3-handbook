"""P4, Chapter 4, fig:ste-hidden. A, the hidden I and P during A -> I -> P, computed with invented constants."""

import math

from _p4_04 import FORMED, FULL, HIDDEN, USED, page, pl, step

from chb.figlib import figure

K1, K2 = 0.10, 0.25                                    # 1/min, invented
a = lambda t: math.exp(-K1 * t)                        # noqa: E731
i = lambda t: K1 / (K2 - K1) * (math.exp(-K1 * t) - math.exp(-K2 * t))  # noqa: E731
TOP = math.log(K2 / K1) / (K2 - K1)
assert abs(K1 * a(TOP) - K2 * i(TOP)) < 1e-12          # at the top the two rates are equal


@figure("p4-04-hidden-made-and-used", size=(FULL, 2.3), kind="graph",
        alt="The amounts against time. A falls from 1 to nearly 0, P rises to nearly 1. The hidden I starts at 0, has its top at about 6 minutes, and goes "
            "back to nearly 0. Left of the top more is made than used, right of it more is used than made.")
def hidden(c):
    page(c, FULL, 2.3)
    f = pl.Frame(c, (0, 40), (0, 1.05), box=(1.35, 0.9, 9.0, 5.3))
    f.axes("t", "c", "min", "mmol/L", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.5, 1), over=0.3)
    f.curve(a, 0, 40, color=USED)
    f.curve(lambda t: 1 - a(t) - i(t), 0, 40, color=FORMED)
    f.curve(i, 0, 40, color=HIDDEN, width=1.8)
    c.helper(f(TOP, 0), f(TOP, i(TOP)))
    c.label(f(3.0, a(3.0)), r"\mathrm{A}", pos="above right", color=USED)
    c.label(f(31, 0.93), r"\mathrm{P}", pos="below", gap=5, color=FORMED)
    c.label(f(TOP, i(TOP)), r"\mathrm{I}", pos="below", color=HIDDEN)
    step(c, 9.6, 4.35, 3.7, 0.75, 1, "A -> I")
    step(c, 9.6, 3.35, 3.7, 0.75, 2, "I -> P")
    c.text((9.6, 2.45), "at the top of I:", pos="right", gap=0, color=HIDDEN)
    c.text((9.6, 1.98), "made as fast as used", pos="right", gap=0, color=HIDDEN)
    c.text((9.6, 1.5), "constants invented", pos="right", gap=0, color="muted")
