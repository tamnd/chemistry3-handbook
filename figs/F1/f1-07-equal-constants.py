"""F1, Chapter 7, fig:req-equal-constants. B for the ratios 0.9, 1 and 1.1 of the two constants; time in units of 1/k1."""

import math

from _f1_07 import A, B, C, middle, top

from chb.figlib import figure
from chb.figlib import physics as ph


def equal(t):
    return t * math.exp(-t)


assert round(equal(1), 3) == 0.368 and [round(middle(top(1, r), 1, r), 3) for r in (0.9, 1.1)] == [0.387, 0.350]
# far closer constants: the three curves become one
assert max(abs(middle(t / 10, 1, r) - equal(t / 10)) for r in (0.99, 1.01) for t in range(1, 60)) < 0.003


@figure("f1-07-equal-constants", size=(4.55, 2.75), kind="graph",
        alt="Three curves that rise from zero to a top near the time 1 and fall again. The highest values are 39 percent for the ratio 0.9, "
            "37 percent for equal constants and 35 percent for the ratio 1.1.")
def equal_constants(c):
    f = ph.Frame(c, (0, 5), (0, 0.44), box=(0, 0, 12.4, 7.4))
    f.axes("k_1t", "B", "", r"\%", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 0.1, 0.2, 0.3, 0.4), yticklabels=("0", "10", "20", "30", "40"), over=0.3)
    c.helper(f(1, 0), f(1, equal(1)))
    c.curve(f.fn(lambda t: middle(t, 1, 0.9)), color=C, width=1.2)
    c.curve(f.fn(lambda t: middle(t, 1, 1.1)), color=A, width=1.2)
    c.curve(f.fn(equal), color=B, width=2.0)
    for i, (name, colour) in enumerate((("ratio 0.9", C), ("equal", B), ("ratio 1.1", A))):
        y = 0.38 - 0.045 * i
        c.segment(f(2.5, y), f(2.95, y), color=colour, width=2.0 if colour == B else 1.2)
        c.text(f(3.1, y), name, pos="right", gap=0, color=colour)
