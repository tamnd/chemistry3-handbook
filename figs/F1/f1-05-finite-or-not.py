"""F1, Chapter 5, fig:are-finite-or-not. The curves 1/x and 1/x^2, and their areas from 1 up to b."""

import math

from _f1_05 import CURVE, THIRD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-05-finite-or-not", size=(FULL, 2.6), kind="graph",
        alt="On the left the curves of 1 over x and 1 over x squared from 1 to 10. Both start at 1 and fall to zero, the second one "
            "faster. On the right their areas from 1 up to b, with b from 1 to 10,000 on a logarithmic axis. The area under 1 over "
            "x is a straight line that reaches 9.2. The area under 1 over x squared stays below 1.")
def finite_or_not(c):
    f = ph.Frame(c, (0, 10), (0, 1.1), box=(0, 0, 7.0, 5.4))
    f.axes("x", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1), over=0.3)
    xs = [1 + 0.1 * i for i in range(91)]
    c.curve([f(x, 1 / x) for x in xs], color=CURVE, width=1.7)
    c.curve([f(x, 1 / x ** 2) for x in xs], color=THIRD, width=1.7)
    c.label(f(3.2, 0.42), "1/x", pos="right", color=CURVE)
    c.label(f(1.62, 0.2), "1/x^2", pos="left", color=THIRD)
    g = ph.Frame(c, (0, 4.3), (0, 11), box=(8.6, 0, 15.4, 5.4))
    g.axes("", "", "", "", xticks=(0, 1, 2, 3, 4), xticklabels=("1", "10", "100", "1000", "10,000"), yticks=(0, 1, 5, 10), over=0.3)
    ls = [0.05 * i for i in range(81)]
    assert round(math.log(1e4), 1) == 9.2 and 1 - 1e-4 < 1
    c.curve([g(v, v * math.log(10)) for v in ls], color=CURVE, width=1.7)
    c.curve([g(v, 1 - 10 ** -v) for v in ls], color=THIRD, width=1.7)
    c.text((0.1, 6.0), "height", pos="right", gap=0)
    c.text((8.7, 6.0), "area from 1 up to b", pos="right", gap=0)
    c.label((15.4, -1.25), "b", pos="left", gap=0)
    c.label(g(2.35, 6.9), "1/x", pos="left", color=CURVE)
    c.label(g(3.2, 1.9), "1/x^2", pos="center", color=THIRD)
