"""F1, Chapter 13, fig:num-euler-steps. Five and ten steps under the curve of a first-order decay, k = 0.0900 per minute."""

from _f1_13 import EXACT, MINUS, PLUS, RATE, decay, euler

import math

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FIVE, TEN = euler(decay, 1.0, 0.0, 2.0, 5), euler(decay, 1.0, 0.0, 1.0, 10)
assert [f"{y:.3f}" for y in FIVE] == ["1.000", "0.820", "0.672", "0.551", "0.452", "0.371"]
assert f"{TEN[-1]:.3f} {EXACT:.3f}" == "0.389 0.407"


@figure("f1-13-euler-steps", size=(FULL, 3.1), kind="graph",
        alt="The share that is left, against the time from 0 to 10 minutes. A smooth curve falls from 1 to 0.407. A chain of ten short straight pieces lies "
            "below it and ends at 0.389. A chain of five longer pieces lies lower still and ends at 0.371. The gap grows on the way.")
def euler_steps(c):
    f = ph.Frame(c, (0, 10), (0.25, 1.0), box=(0, 0, 14, 7.4))
    f.axes("t", r"\mathrm{share\ left}", "min", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0.4, 0.6, 0.8, 1), over=0.2)
    c.curve(f.fn(lambda t: math.exp(-RATE * t)), color="ink", width=1.9)
    c.path([f(i, y) for i, y in enumerate(TEN)], color=MINUS, width=1.2)
    c.points([f(i, y) for i, y in enumerate(TEN)], color=MINUS, r=2.0)
    c.path([f(2 * i, y) for i, y in enumerate(FIVE)], color=PLUS, width=1.5)
    c.points([f(2 * i, y) for i, y in enumerate(FIVE)], color=PLUS, r=2.8)
    c.text(f(10, 0.44), "formula: 0.407", pos="right", gap=8)
    c.text(f(10, 0.389), "ten steps: 0.389", pos="right", gap=8, color=MINUS)
    c.text(f(10, 0.338), "five steps: 0.371", pos="right", gap=8, color=PLUS)
    c.view(-1.0, 18.2, -0.8, 8.2)
