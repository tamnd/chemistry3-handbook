"""F7, Chapter 2, fig:knd-one-axis. Five molecules for the check, none of them with an axis across the main axis."""

from _f7 import page
from _f7_02 import boric_acid, ce, read, sf5cl, show

from chb.figlib import FULL, figure


@figure("f7-02-check-one-axis", size=(FULL, 1.8), kind="molecule-3d",
        alt="Five molecules without axes: methanal, trichloromethane, sulfur chloride pentafluoride with the chlorine atom at the top, boric acid, which is flat with three OH groups bent the same way round, and ethanol.")
def five(c):
    page(c, FULL, 1.8)
    row = [("H2CO", read("formaldehyde"), (38, 14), 0.85), ("CHCl3", read("trichloromethane"), (30, 16), 0.62), ("SF5Cl", sf5cl(), (26, 18), 0.6),
           (r"B(OH)3", boric_acid(), (0, 62), 0.62), ("C2H5OH", read("ethanol"), (50, 14), 0.62)]
    for k, (formula, model, view, scale) in enumerate(row):
        x = 1.35 + 2.69 * k
        show(c, model, (*view, scale, (x, 2.75)))
        c.label((x, 0.45), ce(formula), pos="center")
