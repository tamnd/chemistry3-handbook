"""F1, Chapter 10, fig:wav-line-shape. The real part of the line of a tone that fades with 0.5 s."""

import math

from _f1_10 import FIRST, SECOND, TAU, span
from _f1_10b import real_part

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

HALF = 1 / (2 * math.pi * TAU)
assert round(2 * HALF, 2) == 0.64


@figure("f1-10-line-shape", size=(WIDE, 2.6), kind="graph",
        alt="A peak around nu zero with wide feet, from minus 4 to 4 Hz. Its height is s zero times tau. At half of the height a double arrow marks the width "
            "0.64 Hz.")
def line_shape(c):
    f = ph.Frame(c, (-4, 4), (0, 1), box=(0, 0, 10, 4.0))
    f.axes("", "", "", "", xticks=range(-4, 5), yticks=(0, 0.5, 1), yticklabels=("0", r"\tfrac12 s_0\tau", r"s_0\tau"), over=(0.25, 0.45))
    c.curve(f.fn(lambda v: float(real_part(2 * math.pi * v * TAU)), n=800), color=FIRST, width=1.6)
    span(c, f(-HALF, 0.5), f(HALF, 0.5), "", color=SECOND)
    c.text(f(HALF, 0.5), "width 1/(πτ) = 0.64 Hz", pos="right", gap=6, color=SECOND)
    c.label((10.25, 0), r"\nu-\nu_0\ (\mathrm{Hz})", pos="right", gap=3)
    c.text((0.15, 4.35), "real part of S", pos="right", gap=3)
    c.view(-1.1, 12.4, -0.6, 4.7)
