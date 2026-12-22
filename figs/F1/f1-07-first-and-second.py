"""F1, Chapter 7, fig:req-first-and-second. Order one and order two with the same first half-life of 20 s."""

import math

from _f1_07 import A, B

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

C0, KII = 0.10, 0.50                                    # mol/L and L/(mol s): numbers of the example
K = math.log(2) / 20                                    # 1/s


def first(t):
    return C0 * math.exp(-K * t)


def second(t):
    return C0 / (1 + KII * C0 * t)


assert abs(first(20) - 0.05) < 1e-12 and abs(second(20) - 0.05) < 1e-12 and abs(second(180) - 0.01) < 1e-12
assert round(math.log(10) / K) == 66 and [round(1 / (KII * C0 / 2**i)) for i in range(4)] == [20, 40, 80, 160]


@figure("f1-07-first-and-second", size=(FULL, 3.0), kind="graph",
        alt="Left: two falling curves from 0.10 mol per litre over 200 seconds. They meet at 0.05 after 20 seconds, then order one falls to nearly "
            "nothing while order two still has 0.01 after 180 seconds. Right: bars for four halvings. Order one: 20 seconds each. Order "
            "two: 20, 40, 80 and 160 seconds.")
def first_and_second(c):
    f = ph.Frame(c, (0, 200), (0, 0.105), box=(0, 0, 9.6, 7.0))
    f.axes("t", "c", "s", "mol/L", xticks=(0, 20, 66, 100, 180), yticks=(0, 0.01, 0.05, 0.10), over=0.3)
    c.helper(f(0, 0.05), f(20, 0.05))
    c.helper(f(20, 0), f(20, 0.05))
    c.helper(f(0, 0.01), f(180, 0.01))
    for x in (66, 180):
        c.helper(f(x, 0), f(x, 0.01))
    c.curve(f.fn(first), color=A, width=1.6)
    c.curve(f.fn(second), color=B, width=1.6)
    c.points([f(20, 0.05), f(66.4, 0.01), f(180, 0.01)], color="ink", r=2.6)
    c.text(f(62, 0.036), "order two", pos="right", gap=0, color=B)
    c.text(f(108, 0.0062), "order one", pos="right", gap=0, color=A)
    for i in range(4):
        y = 6.2 - 1.75 * i
        c.text((13.1, y - 0.28), ("100 to 50", "50 to 25", "25 to 12.5", "12.5 to 6.25")[i], pos="left", gap=0)
        for dy, t, colour in ((0, 20, A), (-0.58, 20 * 2**i, B)):
            w = t / 160 * 6.0
            c.polygon([(13.5, y - 0.22 + dy), (13.5 + w, y - 0.22 + dy), (13.5 + w, y + 0.26 + dy), (13.5, y + 0.26 + dy)], fill=tint(colour, 0.35),
                      color=colour, width=0.7)
            c.text((13.7 + w, y + 0.02 + dy), f"{t} s", pos="right", gap=0, color=colour, size="footnotesize")
    c.text((12.4, 7.4), "percent, and the time for it", pos="right", gap=0)
    c.view(-1.2, 20.8, -0.9, 7.9)
