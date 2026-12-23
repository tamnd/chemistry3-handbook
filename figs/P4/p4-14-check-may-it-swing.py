"""P4, Chapter 14, fig:osc-check-may-swing. Four invented curves of a closed vessel."""

import math

from _p4_14 import FORMED, FORWARD, FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

SHAPES = (("A", "fuel", USED, lambda t: 0.62 - 0.03 * t + 0.2 * math.sin(1.9 * t)),
          ("B", "hidden substance", HIDDEN, lambda t: 0.32 + 0.24 * math.exp(-0.16 * t) * math.sin(1.9 * t - 1)),
          ("C", "product", FORMED, lambda t: 0.08 + 0.078 * (t - 0.44 * math.sin(1.9 * t) / 1.0)),
          ("D", "Gibbs energy", FORWARD, lambda t: 0.8 - 0.06 * t + 0.13 * math.sin(1.9 * t)))
_c = SHAPES[2][3]
assert all(_c((i + 1) / 50) > _c(i / 50) for i in range(500))


@figure("p4-14-check-may-it-swing", size=(FULL, 2.0), kind="graph",
        alt="Four small graphs against the time. A: the fuel goes up and down on its way. B: a hidden substance goes up and down with smaller and "
            "smaller waves. C: the product rises like a stair and never falls. D: the Gibbs energy goes up and down on its way down.")
def four(c):
    page(c, FULL, 2.0)
    for i, (name, words, colour, fn) in enumerate(SHAPES):
        x = 0.5 + 3.3 * i
        f = frame(c, (0, 10), (0, 1), (x, 0.8, x + 2.6, 3.7))
        f.axes("t", "", "", "", xticks=(), yticks=(), over=0.15)
        f.curve(fn, 0, 10, color=colour)
        c.text((x + 1.3, 4.6), name, pos="center")
        c.text((x + 1.3, 4.15), words, pos="center", color=colour)
    c.text((13.3, 0.2), "invented", pos="left", gap=0, color="muted")
