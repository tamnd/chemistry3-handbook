"""P7, Chapter 1, fig:mob-why-a-wave. The current through 500 ohm in series with two plates that fill with charge."""

import math

from _p7 import STRUT, page
from _p7_01 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

R, C = 500.0, 1.0e-4                    # ohm, F: 0.1 mA s for each volt
TAU = R * C
U = 0.1                                 # V
assert abs(TAU - 0.05) < 1e-12


def steady(t):
    return 1000 * U / R * math.exp(-t / TAU)          # mA


W = 2 * math.pi * 1000
PEAK = 1000 * U / math.sqrt(R**2 + 1 / (W * C) ** 2)
assert abs(PEAK / (1000 * U / R) - 1) < 1e-4


@figure("p7-01-why-a-wave", size=(FULL, 3.2), kind="graph",
        alt="Two graphs of the current against the time for a voltage of 0.1 volt. Above, a steady voltage: the current starts "
            "at 0.2 milliamperes and falls to almost nothing in 0.2 seconds. Below, a voltage that swings a thousand times in "
            "a second: the current swings between plus and minus 0.2 milliamperes and does not fade.")
def wave(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 0.2), (0, 0.22), box=(1.4, 4.85, 9.2, 7.3))
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2), yticks=(0, 0.1, 0.2), over=0.15)
    names(c, f, "", "current in mA", up=0.18)
    f.curve(steady, 0, 0.2, width=1.4)
    c.text(f(0.2, 0) + (0.3, 0), STRUT + "time in s", pos="right", gap=1)
    c.text((9.75, 6.6), STRUT + "a steady voltage", pos="right", gap=0)
    c.path([f(0, 0.2), f(0.2, 0.2)], color="muted", dash="dashed", width=0.8)
    c.label(f(0.115, 0.2), "U/R", pos="below", gap=3)
    g = ph.Frame(c, (0, 4), (-0.24, 0.24), box=(1.4, 0.75, 9.2, 3.55))
    g.axes("", "", "", "", xticks=(0, 1, 2, 3, 4), yticks=(-0.2, 0, 0.2), over=0.15)
    names(c, g, "", "current in mA", up=0.18)
    g.curve(lambda ms: PEAK * math.sin(W * ms / 1000), 0, 4, width=1.4, n=400)
    c.path([g(0, 0.2), g(4, 0.2)], color="muted", dash="dashed", width=0.8)
    c.text(g(4, -0.24) + (0.3, 0), STRUT + "time in ms", pos="right", gap=1)
    c.text((9.75, 2.7), STRUT + "a thousand waves", pos="right", gap=0)
    c.text((9.75, 2.25), STRUT + "in a second", pos="right", gap=0)
