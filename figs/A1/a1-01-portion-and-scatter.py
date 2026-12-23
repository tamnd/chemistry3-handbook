"""A1, Chapter 1, fig:qst-portion. The scatter against the mass of the portion for one powder in two grinds."""

import math

import numpy as np
from _a1 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

P, RHO = 1 / 1000, 2.0


def constant(width_mm):
    """K_s in grams for balls with this width: the mass for a scatter of 1 percent."""
    grain = RHO * math.pi * (width_mm / 10) ** 3 / 6
    return (1 - P) / P * grain * 1e4


GRINDS = ((0.1, constant(0.1), TITRANT), (0.05, constant(0.05), ANALYTE))
assert abs(GRINDS[0][1] - 10.46) < 0.01 and abs(GRINDS[1][1] - 1.307) < 0.001


@figure("a1-01-portion-and-scatter", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two falling curves of the scatter in percent against the portion from 0 to 12 grams. For grains 0.1 millimetres wide the curve reaches 1 percent at "
            "10.5 grams, for grains 0.05 millimetres wide at 1.3 grams.")
def portion(c):
    page(c, FULL, 2.5)
    f = ph.Frame(c, (0, 12.5), (0, 4.4), box=(1.1, 1.05, 13.0, 5.6))
    c.text((1.3, 5.95), STRUT + "scatter $R$, \\%", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 1, 2, 3, 4), grid=False)
    c.segment(f(0, 1), f(12.3, 1), color="muted", width=1.0, dash="dashed")
    for width, k, colour in GRINDS:
        m = np.linspace(k / 19, 12.3, 300)
        f.curve((m, np.sqrt(k / m)), color=colour, width=2.0)
        c.segment(f(k, 1), f(k, 0), color=colour, width=0.8, dash="dotted")
        c.circle(f(k, 1), 0.12, n=24, fill=colour, color="white", width=0.6)
        q = f(k, 1)
        c.text((q[0] + 0.05, q[1] + 0.1), STRUT + f"{k:.1f} g", pos="above right" if width == 0.05 else "above", color=colour)
    c.text(f(2.9, 2.35), STRUT + "grains 0.1 mm wide", pos="right", color=TITRANT)
    c.text(f(5.6, 0.72), STRUT + "grains 0.05 mm wide", pos="right", color=ANALYTE)
    c.text((7.0, 0.3), STRUT + "mass $m$ of the portion, g", color="mutedtext")
