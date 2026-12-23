"""A1, Chapter 9, fig:grv-wash-with. Silver chloride that 200 mL of a washing liquid can dissolve, against the chloride in it."""

import math

from _a1_09 import ANALYTE, STRUT, TITRANT, page
from _a1_numbers import KSP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.75
LITRE, MOLAR = 0.200, 143.32


def loss(cl):
    """Milligrams of silver chloride, from s(s + cl) = Ksp."""
    k = KSP["AgCl"]
    return LITRE * MOLAR * 1000 * (math.sqrt(cl ** 2 + 4 * k) - cl) / 2


assert (round(loss(0), 2), round(loss(1e-3), 3)) == (0.38, 0.005)


@figure("a1-09-wash-with-what", size=(FULL, H), aspect="auto", kind="graph",
        alt="Both axes in steps of ten. With hardly any chloride in the washing liquid the line is flat at 0.38 milligrams. From about 0.00001 moles per litre on it falls, to 0.005 milligrams at 0.001 moles per litre. "
            "A dashed line at 0.1 milligrams is marked: a good balance sees only what lies over it.")
def wash(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-7, -2), (-3.4, 0.2), box=(1.75, 1.1, 12.9, 6.0))
    f.axes("", "", "", "", xticks=(-7, -6, -5, -4, -3, -2), xticklabels=[f"$10^{{{k}}}$" for k in range(-7, -1)], yticks=(-3, -2, -1, 0), yticklabels=("0.001", "0.01", "0.1", "1"), grid=True)
    c.text((1.85, 6.45), STRUT + "dissolved solid in 200 mL, mg", pos="right", color="mutedtext")
    c.text((7.3, 0.3), STRUT + "chloride in the washing liquid, mol/L", color="mutedtext")
    f.curve(lambda u: math.log10(loss(10 ** u)), -7, -2, color=ANALYTE, width=1.8)
    c.segment(f(-7, -1), f(-2, -1), color=TITRANT, width=1.1, dash="dashed")
    c.text((f(-2, -1)[0] - 0.1, f(0, -1)[1] + 0.28), STRUT + "a good balance begins to see it", pos="left", color=TITRANT)
    for u, t, dx, dy, side in ((-7, "pure water: 0.38 mg", 0.2, -0.36, "right"), (-3, "0.005 mg", 0.2, 0.25, "right")):
        p = f(u, math.log10(loss(10 ** u)))
        c.circle(p, 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
        c.text((p[0] + dx, p[1] + dy), STRUT + t, pos=side)
