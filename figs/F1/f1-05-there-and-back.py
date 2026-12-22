"""F1, Chapter 5, fig:are-there-and-back. A curve that starts at zero and ends at zero, and its slope below."""

import math

from _f1_05 import AREA, CURVE, GAP

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

END = 8.0                                              # mean lives, where the graph ends


def hump(x):
    """t times e to the minus kt, with the time in mean lives and the height in mean lives."""
    return x * math.exp(-x)


def slope(x):
    return (1 - x) * math.exp(-x)


assert abs((hump(1.5 + 1e-5) - hump(1.5 - 1e-5)) / 2e-5 - slope(1.5)) < 1e-8 and slope(1) == 0
UP = sum(slope(0.0005 + 0.001 * i) for i in range(1000)) * 0.001
DOWN = sum(slope(1.0005 + 0.001 * i) for i in range(39000)) * 0.001
assert round(UP, 3) == 0.368 and round(DOWN, 3) == -0.368


@figure("f1-05-there-and-back", size=(WIDE, 3.4), kind="graph",
        alt="Two graphs against the time in mean lives. Above, a curve starts at zero, has its top at one mean life and falls back "
            "to zero. Below, its slope is positive up to one mean life and negative after it. The green area above the axis and "
            "the red area below it have the same size, 0.37.")
def there_and_back(c):
    xs = [0.05 * i for i in range(161)]
    f = ph.Frame(c, (0, END), (0, 0.45), box=(0, 5.2, 11.5, 8.8))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 0.2, 0.4), over=0.3)
    c.curve([f(x, hump(x)) for x in xs], color=CURVE, width=1.7)
    c.label((11.5, 8.0), r"t\,\mathrm{e}^{-kt}", pos="left", color=CURVE, gap=0)
    g = ph.Frame(c, (0, END), (-0.25, 1.05), box=(0, 0, 11.5, 4.0))
    c.polygon([g(0, 0), *(g(x, slope(x)) for x in xs if x <= 1.0001)], fill=tint(AREA, 0.6), color="none", width=0)
    c.polygon([*(g(x, slope(x)) for x in xs if x >= 0.9999), g(END, 0)], fill=tint(GAP, 0.6), color="none", width=0)
    g.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 0.5, 1), over=0.3)
    c.segment(g(0, 0), g(END, 0), color="ink", width=0.7)
    c.curve([g(x, slope(x)) for x in xs], color=CURVE, width=1.7)
    c.text(g(1.15, 0.45), "+0.37", pos="right", color=AREA, gap=0)
    c.text(g(2.7, -0.18), "−0.37", pos="right", color=GAP, gap=0)
    c.text((11.5, 3.2), "its slope", pos="left", color=CURVE, gap=0)
    c.segment(f(1, hump(1)), g(1, 0), color="muted", width=0.8, dash="dashed")
    c.text((11.5, -1.25), "time (mean lives)", pos="left", gap=0)
