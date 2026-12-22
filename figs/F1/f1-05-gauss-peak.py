"""F1, Chapter 5, fig:are-gauss-peak. The bell curve with its height, its sigma and its width at half height."""

import math

from _f1_05 import AREA, CURVE, GAP, HALF_WIDTH, THIRD, peak

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-gauss-peak", size=(WIDE, 2.9), kind="graph",
        alt="A bell curve against the distance from its middle in units of sigma, from minus 4 to 4. It is as high as h. At one sigma "
            "from the middle it is 0.61 h high. At half height it is 2.355 sigma wide. A dashed triangle of the same height and the "
            "same width at half height lies close to it, and the curve has a little more area at its feet.")
def gauss_peak(c):
    f = ph.Frame(c, (-4.2, 4.2), (0, 1.15), box=(0, 0, 11.6, 6.0))
    xs = [-4 + 0.1 * i for i in range(81)]
    w = HALF_WIDTH
    assert abs(peak(w / 2, 1, 1) - 0.5) < 1e-12 and round(math.exp(-0.5), 2) == 0.61
    c.polygon([f(-4, 0), *(f(x, peak(x, 1, 1)) for x in xs), f(4, 0)], fill=tint(AREA, 0.75), color="none", width=0)
    c.path([f(-w, 0), f(0, 1), f(w, 0)], color=THIRD, width=1.0, dash="dashed")
    c.curve([f(x, peak(x, 1, 1)) for x in xs], color=CURVE, width=1.7)
    c.segment(f(-4.2, 0), f(4.2, 0), color="ink", width=0.8)
    for x in range(-4, 5):
        c.segment(f(x, 0), (f(x, 0)[0], -0.12), color="ink", width=0.7)
        c.text((f(x, 0)[0], -0.12), f"−{-x}" if x < 0 else str(x), pos="below", gap=3)
    c.arrow(f(0, 0.5), f(w / 2, 0.5), color=GAP, width=1.1)
    c.arrow(f(0, 0.5), f(-w / 2, 0.5), color=GAP, width=1.1)
    c.label(f(1.3, 0.5), "w", pos="right", color=GAP, gap=3)
    c.arrow(f(0, 0), f(0, 1), color="ink", width=1.0)
    c.label(f(0, 0.72), "h", pos="right", gap=3)
    c.arrow(f(0, 0.18), f(1, 0.18), color=THIRD, width=1.1)
    c.segment(f(1, 0), f(1, peak(1, 1, 1)), color=THIRD, width=0.7)
    c.label(f(0.5, 0.18), "\\sigma", pos="above", color=THIRD, gap=2)
    c.text((11.6, -1.25), "distance from the middle, in units of σ", pos="left", gap=0)
