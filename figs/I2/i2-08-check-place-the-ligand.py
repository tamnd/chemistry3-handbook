"""I2, Chapter 8, fig:mlo-check-place. Four unknown ligands and what their clouds beside the bond are like."""

from _i2_08 import page
from chb.figlib import FULL, figure
from chb.figlib.table import Table


@figure("i2-08-check-place-the-ligand", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four ligands. P: no charge, no full cloud beside the bond, no low empty one. Q: charge 1 minus, a full cloud beside the bond, no low empty one. R: no charge, a full cloud that lies very low, and a low "
            "empty one. S: charge 2 minus, two full clouds beside the bond, no low empty one.")
def check_place_the_ligand(c):
    page(c, FULL, 1.75)
    rows = [["ligand", "charge", "full cloud beside the bond", "low empty cloud beside the bond"], ["P", "0", "no", "no"], ["Q", "$1-$", "yes, high", "no"], ["R", "0", "yes, but deep down", "yes"],
            ["S", "$2-$", "yes, two, high", "no"]]
    Table(c, [[r"\strut " + w for w in r] for r in rows], height=0.78, widths=[1.6, 1.8, 4.4, 5.0], at=(0.3, 4.2), align=["center"] * 4)
