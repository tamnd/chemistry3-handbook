"""P3, Chapter 7, fig:pot-problem-heat-of-mixing. The enthalpy of mixing of a model pair, with a ruler."""

from _p3_07 import tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
HEAT = "#BE123C"
XT = 0.25


def h(x):
    return -6.0 * x * (1 - x)


S = -6.0 * (1 - 2 * XT)
LEFT, RIGHT = h(XT) - XT * S, h(XT) + (1 - XT) * S
assert (LEFT, RIGHT) == (-0.375, -3.375) and tint(HEAT, 0.5)


@figure("p3-07-problem-heat-of-mixing", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A curve of the enthalpy of mixing against the mole fraction of B, zero at both ends and minus 1.5 kJ/mol in the middle. A ruler "
            "touches it at 0.25. The ruler meets the left edge a little below zero and the right edge between minus 3 and minus 3.5.")
def heat(c):
    ph.plot_frame(c, 0, 1, -4, 0, x=r"x_\mathrm{B}", y=r"\Delta_\mathrm{mix}H", yunit="kJ/mol", xticks=[0, 0.25, 0.5, 0.75, 1],
                  yticks=[-4, -3.5, -3, -2.5, -2, -1.5, -1, -0.5, 0])
    c.function(h, 0, 1, color=HEAT, width=1.7)
    c.segment((0, LEFT), (1, RIGHT), width=1.2)
    c.point((XT, h(XT)), r=2.6)
