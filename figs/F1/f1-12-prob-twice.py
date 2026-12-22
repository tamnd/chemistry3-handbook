"""F1, Chapter 12, fig:apx-prob-twice. The miss of three terms of the exponential, in units of the first missing term."""

import math

from _f1_12 import MORE, SHORT
from _f1_12d import twice

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-12-prob-twice", size=(WIDE, 2.7), kind="graph",
        alt="The miss divided by the first missing term, against x from 0 to 2.6. It starts at 1, is 1.31 at x equal 1, and reaches 2 near x equal 2.3. "
            "The dashed bound starts at 1 as well, climbs faster and reaches 2 near 0.7.")
def prob_twice(c):
    f = ph.Frame(c, (0, 2.7), (0, 3.1), box=(0, 0, 13.4, 8.8))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=(0, 1, 2, 3), over=0.25, grid=True)
    c.label((13.9, 0), "x", pos="right", gap=0)
    c.text((0.3, 9.4), "miss, in first missing terms", pos="right", gap=0)
    c.segment(f(0, 2), f(2.7, 2), color="muted", width=1.2)
    c.curve(f.fn(math.exp, 0, math.log(3)), color=SHORT, width=1.4, dash="dashed")
    c.curve(f.fn(twice, 0, 2.6), color=MORE, width=1.9)
    c.label(f(0.88, 2.62), r"\mathrm{e}^x", pos="left", gap=3, color=SHORT)
    c.text(f(1.55, 1.36), "the miss", pos="right", gap=2, color=MORE)
