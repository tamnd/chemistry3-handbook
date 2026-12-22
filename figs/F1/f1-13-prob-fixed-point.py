"""F1, Chapter 13, fig:num-prob-own-exponent. The equation x = exp(-x): two curves that cross, and the path of a number that is put back in."""

import math

from _f1_13 import FOURTH, MINUS, PLUS, ROOT

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

W = 0.5
for _ in range(200):
    W = math.exp(-W)
PATH = [0.2]
for _ in range(5):
    PATH.append(math.exp(-PATH[-1]))
assert f"{W:.6f}" == "0.567143"


@figure("f1-13-prob-fixed-point", size=(WIDE, 3.2), kind="graph",
        alt="The straight line of x rises from 0 to 1 and the curve of the exponential of -x falls from 1 to 0.37. They cross near 0.57. A thin path starts at 0.2, goes up to the curve, "
            "right to the line, down to the curve, left to the line, and so on around the crossing in ever smaller squares.")
def fixed(c):
    f = ph.Frame(c, (0, 1), (0, 1), box=(0, 0, 8.6, 8.6))
    f.axes("x", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 0.5, 1), over=0.2)
    c.path([f(0, 0), f(1, 1)], color=MINUS, width=1.6)
    c.curve(f.fn(lambda x: math.exp(-x)), color=PLUS, width=1.6)
    pts = [f(PATH[0], 0)]
    for x, y in zip(PATH, PATH[1:], strict=False):
        pts += [f(x, y), f(y, y)]
    c.path(pts, color=FOURTH, width=0.9)
    c.points([f(W, W)], color=ROOT, r=3.2)
    c.text(f(1, 1), "$x$", pos="right", gap=6, color=MINUS)
    c.text(f(1, math.exp(-1)), r"$\mathrm{e}^{-x}$", pos="right", gap=6, color=PLUS)
    c.text(f(0.2, 0.1), "put back in", pos="right", gap=5, color=FOURTH)
    c.view(-0.9, 10.8, -0.8, 9.4)
