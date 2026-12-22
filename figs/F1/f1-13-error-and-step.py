"""F1, Chapter 13, fig:num-error-and-step. The error after 10 minutes against the length of the step, for three methods."""

import math

from _f1_13 import EXACT, MINUS, PLUS, ROOT, end, euler, heun, order_four

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COUNTS = (5, 10, 20, 40)


def points(method):
    return [(math.log10(10 / n), math.log10(abs(end(method, n) - EXACT))) for n in COUNTS]


for _m, _order in ((euler, 1), (heun, 2), (order_four, 4)):      # half the step: the error falls by 2, 4, 16
    _p = points(_m)
    assert all(abs((a[1] - b[1]) / (a[0] - b[0]) - _order) < 0.12 for a, b in zip(_p, _p[1:], strict=False))


@figure("f1-13-error-and-step", size=(FULL, 3.3), kind="graph",
        alt="The error on a scale with powers of ten, from one thousand-millionth to one tenth, against the length of the step, also with equal ratios, 0.25 to 2 minutes. "
            "Three straight rows of points. The method of Euler is on top and falls slowly to the left, by 2 for each halving. The method of Heun falls by 4. "
            "The method with four slopes lies far below and falls by 16.")
def error_and_step(c):
    f = ph.Frame(c, (math.log10(0.22), math.log10(2.3)), (-9.6, -1), box=(0, 0, 12.5, 7.8))
    f.axes(r"\mathrm{step}", r"\mathrm{error}", "min", "", xticks=[math.log10(10 / n) for n in reversed(COUNTS)], xticklabels=["0.25", "0.5", "1", "2"],
           yticks=(-9, -7, -5, -3, -1), yticklabels=["10^{-9}", "10^{-7}", "10^{-5}", "10^{-3}", "10^{-1}"], over=0.2)
    for method, col, name, dy in ((euler, PLUS, "Euler: 2 times less", 0), (heun, MINUS, "Heun: 4 times less", 0),
                                  (order_four, ROOT, "four slopes: 16 times less", 0)):
        p = points(method)
        c.path([f(*q) for q in p], color=col, width=1.5)
        c.points([f(*q) for q in p], color=col, r=3)
        c.text(f(p[0][0], p[0][1] + dy), name, pos="right", gap=9, color=col)
    c.view(-1.4, 19.2, -0.9, 8.6)
