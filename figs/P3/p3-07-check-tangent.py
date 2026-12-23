"""P3, Chapter 7, fig:pot-check-tangent. For a question: a mixture of two liquids with a ruler."""

from _p3_07 import tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

COLOURS = "real"


def v(x):
    return 40 + 4 * x - 8 * x * (1 - x)


def slope(x):
    return 4 - 8 * (1 - 2 * x)


XT = 0.5
assert v(XT) - XT * slope(XT) == 38 and v(XT) + (1 - XT) * slope(XT) == 42 and slope(0.25) == 0
assert tint("#6D28D9", 0.5)


@figure("p3-07-check-tangent", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="A sagging curve of the volume of one mole of mixture against the mole fraction, from 40 at 0 to 44 at 1, on squared "
            "paper. A ruler touches it at the mole fraction 0.5.")
def check(c):
    ph.plot_frame(c, 0, 1, 36, 45, x=r"x_\mathrm{B}", y=r"V_\mathrm{m}", yunit="cm³/mol", xticks=[0, 0.25, 0.5, 0.75, 1],
                  yticks=[36, 37, 38, 39, 40, 41, 42, 43, 44, 45])
    c.function(v, 0, 1, color="#6D28D9", width=1.7)
    c.segment((0, 38), (1, 42), width=1.2)
    c.point((XT, v(XT)), r=2.6)
