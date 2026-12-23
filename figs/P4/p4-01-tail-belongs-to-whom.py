"""P4, Chapter 1, fig:rat-tail-belongs-to-whom. One record, two worlds: reaction and sensor exchanged."""

import math

from _p4_01 import BACK, FORWARD, FULL, frame, page

from chb.figlib import figure


def missing(k, w, t):
    """1 - S for a product from 0 to 1 that a sensor with the constant w = 1/tau follows."""
    return (w * math.exp(-k * t) - k * math.exp(-w * t)) / (w - k)


TS = list(range(0, 61, 3))
assert all(abs(missing(0.05, 0.5, t) - missing(0.5, 0.05, t)) < 1e-12 for t in TS)
lg = math.log10


@figure("p4-01-tail-belongs-to-whom", size=(FULL, 2.55), kind="graph",
        alt="What is missing, on a logarithmic axis from 1 to 0.01, against the time up to 60 seconds. The dots start flat and then fall on a "
            "straight line. In world 1 the reaction itself is a slow line just below the dots. In world 2 the reaction is a steep line that "
            "reaches 0.01 after 9 seconds. Two cards on the right give the constants, which are exchanged.")
def worlds(c):
    page(c, FULL, 2.55)
    f = frame(c, (0, 60), (-2, 0.1), (1.15, 0.9, 7.6, 5.55))
    f.axes("t", "1 - S", "s", xticks=range(0, 61, 20), yticks=(-2, -1, 0), yticklabels=["0.01", "0.1", "1"], over=0.3)
    f.curve(lambda t: lg(math.exp(-0.05 * t)), 0, 60, color=FORWARD, width=1.1)
    f.curve(lambda t: lg(math.exp(-0.5 * t)), 0, 2 * math.log(10) / 0.5, color=BACK, width=1.1, dash="dashed")
    for t in TS:
        c.point(f(t, lg(missing(0.05, 0.5, t))), color="ink", r=1.9)
    c.text(f(33, lg(missing(0.05, 0.5, 33))), "what you see", pos="above right", gap=5)
    for y, name, colour, a, b in ((4.05, "world 1", FORWARD, "0.05", "0.5"), (1.45, "world 2", BACK, "0.5", "0.05")):
        c.rounded_rect(8.9, y - 0.85, 13.2, y + 1.0, 0.12, color=colour, width=0.9, fill="white")
        c.text((9.15, y + 0.62), name, pos="right", gap=0, color=colour)
        for v, words, n in ((0.05, "reaction", a), (-0.5, "sensor", b)):
            c.text((9.15, y + v), words, pos="right", gap=0)
            c.label((12.95, y + v), n + "\\,/\\text{s}", pos="left", gap=0)
    c.text(f(9.5, -1.8), "reaction 2", pos="right", gap=0, color=BACK)
    c.text(f(21, lg(math.exp(-0.05 * 21))), "reaction 1", pos="below left", gap=4, color=FORWARD)
