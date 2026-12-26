"""F7, Chapter 8, fig:wig-check-how-many. Five molecules with their formulas, for the check."""

from _f7 import page
from _f7_08 import formula

from chb.figlib import FULL, figure, models, molecules

ONES = (("hydrogen-cyanide", "HCN", 1.35, 0, 0), ("sulfur-dioxide", "SO2", 3.95, 0, 0), ("ethyne", "C2H2", 6.6, 0, 0), ("methanol", "CH3OH", 9.2, 70, 12),
        ("xenon-tetrafluoride", "XeF4", 11.9, 45, 30))


@figure("f7-08-check-how-many-shakes", size=(FULL, 1.8), kind="molecule-3d",
        alt="Five molecules as balls and sticks. Hydrogen cyanide is a straight line of three atoms. Sulfur dioxide is bent and has three atoms. Ethyne is a straight line of four atoms. Methanol has six atoms. Xenon tetrafluoride is a flat square with xenon in the middle, five atoms.")
def five(c):
    page(c, FULL, 1.8)
    for name, f, x, turn, tilt in ONES:
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), turn, tilt, scale=0.78, at=(x, 2.8))
        c.label((x, 0.6), formula(f), pos="center")
