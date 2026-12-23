"""S14, Chapter 6, fig:shp-two-and-three. Beryllium chloride and boron trifluoride, on paper and as models."""

from _s14 import page
from _s14_06 import flat, mol, near, shape

from chb.figlib import FULL, figure


@figure("s14-06-two-and-three", size=(FULL, 1.75), kind="molecule-3d",
        alt="Left, beryllium chloride: a Lewis structure with two single bonds at Be, and a model with the three balls on one line and "
            "180 degrees. Right, boron trifluoride: a Lewis structure with three single bonds at B, and a model with three F at the "
            "corners of a flat triangle and 120 degrees between them.")
def two_three(c):
    page(c, FULL, 1.75)
    near(c, mol("beryllium-chloride"), (1, 2, 3), 180)
    near(c, mol("boron-trifluoride"), (2, 1, 3), 120)
    flat(c, (2.55, 3.35), [("Be", 0, 0), ("Cl", -1.1, 0), ("Cl", 1.1, 0)], [(0, 1, 1), (0, 2, 1)], bond=1.15, gap=0.3, pairs=False)
    shape(c, 2, 0, turn=0, tilt=0, scale=1.0, at=(2.55, 1.65), centre="Be", ends="Cl", bond=1.5)
    c.arc((2.55, 1.65), 0.62, 0, 180, width=0.8)
    c.label((2.55, 2.3), r"180^\circ", pos="above", gap=1)
    flat(c, (7.15, 2.4), [("B", 0, 0), ("F", 0, 1), ("F", -0.87, -0.5), ("F", 0.87, -0.5)], [(0, k, 1) for k in (1, 2, 3)], bond=1.1, pairs=False)
    shape(c, 3, 0, turn=0, tilt=0, scale=1.0, at=(11.0, 2.2), centre="B", ends="F", bond=1.45, marks=[(1, 2, r"120^\circ", 0.62)])
    c.text((2.55, 0.35), "2 groups: a straight line", size="small")
    c.text((9.1, 0.35), "3 groups: a flat triangle", size="small")
    c.segment((5.15, 0.3), (5.15, 4.1), color="light", width=0.8)
