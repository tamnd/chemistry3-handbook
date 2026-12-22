"""F1, Chapter 7, fig:req-second-line. The two reactions on a logarithmic axis and on an axis of 1/c."""

import math

from _f1_07 import A, B

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

C0, KII, K = 0.10, 0.50, math.log(2) / 20               # mol/L, L/(mol s), 1/s: the numbers of the example


@figure("f1-07-second-line", size=(FULL, 2.8), kind="graph",
        alt="Left: the logarithm of c over c0 against the time to 100 seconds. Order one is a falling straight line, order two bends and gets "
            "flatter. Right: one over c. Order two is a rising straight line from 10 to 60 litres per mole, and order one bends upward.")
def second_line(c):
    f = ph.Frame(c, (0, 100), (-3.6, 0), box=(0, 0, 8.4, 6.0))
    c.path([f(0, 0), f(104, 0)], width=0.7, arrow="->")
    c.path([f(0, -3.7), f(0, 0.3)], width=0.7, arrow="->")
    for t in (20, 40, 60, 80, 100):
        c.segment(f(t, -0.05), f(t, 0.05), width=0.6)
        c.label(f(t, 0), str(t), pos="above", gap=2, size="footnotesize")
    for y in (-3, -2, -1, 0):
        c.segment(f(-1, y), f(1, y), width=0.6)
        c.label(f(0, y), str(y), pos="left", gap=3, size="footnotesize")
    c.label(f(4, -3.45), r"\ln\frac{c}{c_0}", pos="right", gap=0)
    one, two = (lambda t: C0 * math.exp(-K * t)), (lambda t: C0 / (1 + KII * C0 * t))
    c.curve(f.fn(lambda t: math.log(one(t) / C0)), color=A, width=1.7)
    c.curve(f.fn(lambda t: math.log(two(t) / C0)), color=B, width=1.7)
    c.text(f(110, 0), "s", pos="above", gap=2)
    c.text(f(62, -2.95), "order one", pos="left", gap=0, color=A)
    c.text(f(62, -1.0), "order two", pos="right", gap=0, color=B)
    g = ph.Frame(c, (0, 100), (0, 105), box=(11.2, 0, 19.6, 6.0))
    g.axes("t", r"1/c", "s", "L/mol", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 10, 20, 60, 100), over=0.25)
    assert round(1 / two(100)) == 60 and round(1 / one(66.4386)) == 100
    c.curve(g.fn(lambda t: 1 / two(t)), color=B, width=1.7)
    c.curve(g.fn(lambda t: 1 / one(t), 0, 66), color=A, width=1.7)
    c.text(g(46, 72), "order one", pos="left", gap=0, color=A)
    c.text(g(66, 34), "order two", pos="right", gap=0, color=B)
    c.view(-1.0, 20.8, -0.8, 7.2)
