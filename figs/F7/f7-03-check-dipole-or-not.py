"""F7, Chapter 3, fig:fbd-dipole-or-not. Five molecules for the check."""

from _f7_02 import ce, read, show
from _f7_03 import page

from chb.figlib import FULL, figure

ROW = [("sulfur-dioxide", "SO2", (0, 8), 0.62), ("sulfur-trioxide", "SO3", (18, 30), 0.62), ("phosphorus-pentafluoride", "PF5", (18, 22), 0.55),
       ("bromine-pentafluoride", "BrF5", (24, 22), 0.52), ("xenon-difluoride", "XeF2", (24, 0), 0.5)]


@figure("f7-03-check-dipole-or-not", size=(FULL, 1.75), kind="molecule-3d",
        alt="Five molecules in a row, with their formulas: bent sulfur dioxide, flat sulfur trioxide with three equal corners, phosphorus pentafluoride with three fluorine atoms around and two on the axis, bromine pentafluoride shaped like a pyramid with four fluorine atoms around and one on the axis, and xenon difluoride in a straight line.")
def five(c):
    page(c, FULL, 1.75)
    for k, (name, formula, way, scale) in enumerate(ROW):
        x = 1.4 + 2.67 * k
        show(c, read(name), (*way, scale, (x, 2.7)))
        c.label((x, 0.55), ce(formula), pos="center")
