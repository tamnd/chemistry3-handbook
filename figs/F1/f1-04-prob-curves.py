"""F1, Chapter 4, fig:slo-prob-curves. Four made-up concentrations, for the problem on height and slope."""

import math

from _f1_04 import AIR, OTHER, SLOPE, THIRD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

CURVES = {"A": (lambda t: 8 * math.exp(-0.05 * t), AIR, (5.2, "above")),
          "B": (lambda t: 4 * math.exp(-0.5 * t), SLOPE, (2.6, "above right")),
          "C": (lambda t: 5 * (1 - math.exp(-0.2 * t)), OTHER, (9.3, "above")),
          "D": (lambda t: 7 - 0.6 * t, THIRD, (2.7, "below left"))}


def order(t, slopes):
    """The names, the largest first, by height or by the size of the slope at the time t."""
    h = 1e-5

    def size(name):
        fn = CURVES[name][0]
        return abs(fn(t + h) - fn(t - h)) / (2 * h) if slopes else fn(t)

    return "".join(sorted(CURVES, key=size, reverse=True))


assert (order(1, False), order(8, False), order(1, True), order(8, True)) == ("ADBC", "ACDB", "BCDA", "DACB")


@figure("f1-04-prob-curves", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Four curves over ten minutes. A falls slowly from 8 to 4.9 millimoles per litre. B falls fast from 4 to nearly "
            "zero. C rises from zero and gets flatter, up to 4.3. D is a straight line that falls from 7 to 1.")
def prob_curves(c):
    ph.plot_frame(c, 0, 10, 0, 8.4, x="t", y="c", xunit="min", yunit="mmol/L", xticks=range(0, 11), yticks=range(0, 9, 2))
    for name, (fn, colour, (at, pos)) in CURVES.items():
        c.curve([(0.1 * i, fn(0.1 * i)) for i in range(100)], color=colour, width=1.5)
        c.label((at, fn(at)), rf"\mathrm{{{name}}}", pos=pos, color=colour)
    for t in (1, 8):
        c.segment((t, 0), (t, 8.4), color="gray", width=0.6, dash="dashed")
