"""F1, Chapter 13, fig:num-prob-keeps-the-sum. A program for A to B to C whose sum is always 1, and whose rule is wrong."""

import math

from _f1_13 import MINUS, PLUS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ONE, TWO, STEP = 0.10, 0.05, 2.0                      # per minute, per minute, minutes


def program(n=5):
    a, b, c = 1.0, 0.0, 0.0
    out = [(a, b, c)]
    for _ in range(n):
        go, on = ONE * STEP * a, TWO * STEP * a        # the fault: the second loss is taken from A, and it should be taken from B
        a, b, c = a - go, b + go - on, c + on
        out.append((a, b, c))
    return out


def formula(t):
    a = math.exp(-ONE * t)
    b = ONE / (TWO - ONE) * (math.exp(-ONE * t) - math.exp(-TWO * t))
    return a, b, 1 - a - b


RUN = program()
assert [f"{x:.3f}" for x in RUN[-1]] == ["0.328", "0.336", "0.336"] and all(abs(sum(r) - 1) < 1e-12 for r in RUN)


@figure("f1-13-prob-keeps-the-sum", size=(FULL, 2.9), kind="graph",
        alt="The shares of A, B and C over 10 minutes. The points of the program for A lie a little below the curve of the formula. The points for B and for C lie on top of each other "
            "and climb to 0.34. The curve of B climbs to 0.48, and the curve of C starts level and reaches 0.15.")
def keeps(c):
    f = ph.Frame(c, (0, 10), (0, 1), box=(0, 0, 13.6, 7))
    f.axes("t", r"\mathrm{share}", "min", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1), over=0.2)
    for k, (col, name) in enumerate(((PLUS, "A"), (MINUS, "B"), (ROOT, "C"))):
        c.curve(f.fn(lambda t, k=k: formula(t)[k]), color=col, width=1.4)
        c.text(f(10, formula(10)[k]), f"{name}, formula", pos="right", gap=8, color=col)
        c.points([f(STEP * i, r[k]) for i, r in enumerate(RUN)], color=col, r=4.2 if k == 1 else 2.6, hollow=k == 1)
    c.text(f(10, 0.255), "B and C, program", pos="right", gap=8)
    c.view(-1.0, 18.4, -0.8, 7.8)
