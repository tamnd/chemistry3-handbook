"""P4, Chapter 14, fig:osc-check-s-curve. Two flasks with an S-curve each, without and with a pinch of product at the start."""

import math

from _p4_14 import FORMED, FULL, GREY, frame, helped, page

from chb.figlib import figure

PINCH = 0.05


def chain(t, k1=0.45, k2=0.9):
    """The product of A -> I -> P, in parts of A."""
    return 1 - (k2 * math.exp(-k1 * t) - k1 * math.exp(-k2 * t)) / (k2 - k1)


@figure("p4-14-check-s-curve", size=(FULL, 2.4), kind="graph",
        alt="Two graphs of the product against the time, each with two curves. In flask 1 the curve without a pinch is an S, and the curve with a pinch "
            "of product at the start is the same S much earlier. In flask 2 the curve without a pinch is an S too, and with a pinch it is the same "
            "curve a little higher and not earlier.")
def flasks(c):
    page(c, FULL, 2.4)
    for i, (x, word) in enumerate(((1.0, "flask 1"), (7.9, "flask 2"))):
        f = frame(c, (0, 12), (0, 1.1), (x, 0.95, x + 5.1, 4.9))
        f.axes("t", "\\text{product}", "min", "", xticks=(0, 4, 8, 12), yticks=(0, 0.5, 1), over=0.15)
        if i == 0:
            f.curve(lambda t: 0.002 + helped(t, 0.002), 0, 12, color=GREY)
            f.curve(lambda t: PINCH + helped(t, PINCH), 0, 11, color=FORMED)
        else:
            f.curve(chain, 0, 12, color=GREY)
            f.curve(lambda t: PINCH + chain(t), 0, 12, color=FORMED)
        c.text((x + 2.6, 5.75), word, pos="center")
    c.text((7.0, 0.2), "with a pinch of product", pos="right", gap=0, color=FORMED)
    c.text((1.0, 0.2), "without", pos="right", gap=0, color=GREY)
    c.text((13.3, 0.2), "invented", pos="left", gap=0, color="muted")
