"""F1, Chapter 2, fig:lgs-slope-one. Powers of 2, of e and of 3 near zero, each with its tangent at zero."""

import math

from _f1_02 import BLUE, GREEN, VIOLET

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-02-slope-one", size=(FULL, 2.4), panels=3, kind="graph",
        alt="Three graphs near x equal to 0. The curves of 2, e and 3 to the power x all go through 1 at x = 0. Their tangents there rise "
            "by 0.69, by 1.00 and by 1.10 for one step to the right.")
def slope_one(*panels):
    for c, base, words, colour in zip(panels, (2, math.e, 3), ("2^{x}", r"\mathrm{e}^{x}", "3^{x}"), (BLUE, GREEN, VIOLET), strict=True):
        f = ph.Frame(c, (-1, 1.15), (0, 3.2), box=(0, 0, 6.0, 7.4))
        f.axes("x", "", "", "", xticks=(-1, 0, 1), yticks=(1, 2, 3), over=0.3)
        c.segment(f(0, 0), f(0, 3.2), color="light", width=0.8)
        slope = math.log(base)
        c.curve(f.fn(lambda x, b=base: b ** x, -1, 1.05, n=120), color=colour, width=1.9)
        c.segment(f(-0.85, 1 - 0.85 * slope), f(1.1, 1 + 1.1 * slope), color="ink", width=1.0)
        c.path([f(0, 1), f(1, 1), f(1, 1 + slope)], color="muted", width=0.9, dash="dashed")
        c.points([f(0, 1)], color=colour, r=2.8)
        c.label(f(0.5, 1), "1", pos="below", gap=4)
        c.label(f(1, 1 + slope / 2), f"{slope:.2f}", pos="right", gap=4)
        c.label(f(-0.6, 2.7), words, pos="center", color=colour)
        assert abs((base ** 1e-6 - 1) / 1e-6 - slope) < 1e-5
