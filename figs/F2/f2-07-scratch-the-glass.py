"""F2, Chapter 7, fig:cry-scratch-the-glass. Three ways to offer a start to a solution that waits."""

from _f2_07 import PUSH, STEEL, rod
from _f2_07_clean import PRODUCT, conical, inner, plate_crystal

from chb.figlib import FULL, figure

LEVEL = 4.4


@figure("f2-07-scratch-the-glass", size=(FULL, 2.6), panels=3, cols=3, kind="apparatus",
        alt="Three conical flasks with clear liquid. In the first a glass rod touches the wall under the liquid, and small crystals sit along a line there. In the second a small crystal falls in "
            "from the neck. In the third a rod with a white crust at its end is just over the liquid.")
def three(a, b, c):
    for k in (a, b, c):
        k.view(-5.2, 5.2, -0.8, 14.6)
        k.segment((-4.8, -0.12), (4.8, -0.12), color=STEEL, width=3.0)
    conical(a, (0, 0), level=LEVEL)
    z = 1.4
    x = -inner(6.4, 10.5, 1.15, z) + 0.2
    rod(a, (x + 0.12, z), (1.7, 14.2))
    for k in range(6):
        v = 0.8 + 0.42 * k
        plate_crystal(a, (-inner(6.4, 10.5, 1.15, v) + 0.24, v), 0.2, 35 * (-1) ** k)
    a.arrow((-3.95, 1.2), (-3.4, 3.2), color=PUSH, width=1.3)
    a.arrow((-3.4, 3.2), (-3.95, 1.2), color=PUSH, width=1.3)
    conical(b, (0, 0), level=LEVEL)
    plate_crystal(b, (0.0, 7.6), 0.38, 25)
    b.arrow((0.0, 7.0), (0.0, 5.0), color=PUSH, width=1.4)
    conical(c, (0, 0), level=LEVEL)
    rod(c, (0.0, 5.6), (0.55, 14.2))
    for k, (u, v) in enumerate(((-0.22, 5.65), (0.22, 5.7), (0.0, 5.45), (-0.2, 6.15), (0.28, 6.2), (-0.14, 6.6), (0.26, 6.75))):
        plate_crystal(c, (u, v), 0.2, 50 * k, PRODUCT)
    c.arrow((1.5, 13.2), (1.2, 10.9), color=PUSH, width=1.4)
