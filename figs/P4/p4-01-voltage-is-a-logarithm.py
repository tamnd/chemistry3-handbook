"""P4, Chapter 1, fig:rat-voltage-is-a-logarithm. One decay as a concentration and as a voltage."""

import math

from _p4_01 import FORWARD, FULL, USED, frame, page

from chb.figlib import figure

STEP = 59.16 * math.log10(2)                           # mV for a half, one charge, 25 °C
assert round(STEP, 1) == 17.8


@figure("p4-01-voltage-is-a-logarithm", size=(FULL, 2.2), kind="graph",
        alt="Left, a concentration that halves again and again: 1, one half, a quarter, an eighth, on a curve that gets flatter. "
            "Right, the voltage at the same moments: it goes down by 17.8 millivolts for each half, on a straight line.")
def two_looks(c):
    page(c, FULL, 2.2)
    f = frame(c, (0, 4), (0, 1), (0.95, 0.8, 5.0, 4.75))
    f.axes("t", "c/c_0", "\\text{half-lives}", xticks=range(5), yticks=(0, 0.25, 0.5, 1), yticklabels=["0", "0.25", "0.50", "1"], over=0.3)
    f.curve(lambda t: 0.5 ** t, 0, 4, color=USED)
    g = frame(c, (0, 4), (-80, 0), (8.4, 0.8, 12.45, 4.75))
    g.axes("t", "E - E_0", "", "mV", xticks=range(5), yticks=(-80, -60, -40, -20, 0), over=0.3)
    g.curve(lambda t: -STEP * t, 0, 4, color=FORWARD)
    for i in range(1, 4):
        f.point(i, 0.5 ** i, color=USED, r=2)
        g.point(i, -STEP * i, color=FORWARD, r=2)
        c.path([g(i - 1, -STEP * (i - 1)), g(i, -STEP * (i - 1)), g(i, -STEP * i)], color="muted", width=0.6)
    c.label(g(1, -STEP / 2), "-17.8", pos="right", gap=3, tick=True)
    c.label(g(2, -1.5 * STEP), "-17.8", pos="right", gap=3, tick=True)
    c.label(g(3, -2.5 * STEP), "-17.8", pos="right", gap=3, tick=True)
