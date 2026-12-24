"""I2, Chapter 3, fig:cis-check-shape. Four unknown metals with the number of forms that were found."""

from _i2_03 import page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

ROWS = (("P", r"$\mathrm{MA_4B_2}$", "3"), ("Q", r"$\mathrm{M(AA)_2B_2}$", "3"), ("R", r"$\mathrm{MA_3B_2C}$", "5"), ("S", r"$\mathrm{MA_2B_2C_2}$", "5"))


@figure("i2-03-check-which-shape", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="A table with four rows. P: four A and two B, 3 forms found. Q: two ligands with two hands and two B, 3 forms found. R: three A, two B and one C, 5 "
            "forms found. S: two of each, 5 forms found. The columns for hexagon, prism and octahedron are empty.")
def check_which_shape(c):
    page(c, FULL, 1.75)
    t = tb.Table(c, [[a, b, n, "", "", ""] for a, b, n in ROWS], head=["", "formula", "forms found", "hexagon?", "prism?", "octahedron?"], height=0.8,
                 widths=[0.9, 3.0, 2.4, 2.2, 2.1, 2.5], at=(0.12, 4.22))
    t.tint(col=2, color="#B45309", k=0.88)
