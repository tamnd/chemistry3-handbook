"""B2, Chapter 9: the first circle."""

from _b2_09 import (
    INK,
    METAL,
    NITROGEN,
    SECOND,
    lines,
    molecule,
    page,
    step,
    tail,
    words,
)
from chb.figlib import FULL, figure


@figure("b2-09-the-first-circle", size=(FULL, 3.6), aspect="auto", kind="mechanism",
        alt="A circle of four molecules, of which only the ends are drawn. Ornithine takes one carbon and one nitrogen atom from "
            "carbamoyl phosphate and becomes citrulline. Citrulline and aspartate become argininosuccinate, with ATP. Fumarate "
            "leaves, and arginine is left. Water cuts arginine into urea and ornithine. The number of each of the five steps stands "
            "beside its arrow.")
def the_first_circle(c):
    page(c, FULL, 3.6)
    B = 0.62
    molecule(c, (4.9, 7.75), "NC(=O)OP(=O)([O-])[O-]", [(0, 0), (1, 0.5), (1, 1.5), (2, 0), (3, 0.5), (3, 1.5), (4.1, 0.5), (3, -0.55)], B, [(1, NITROGEN)])
    lines(c, 1.95, 8.3, [r"$\mathrm{NH_4^+ + HCO_3^-}$", r"2 ATP $\to$ 2 ADP + P$_\mathrm{i}$"])
    c.arrow((3.75, 8.05), (4.5, 8.05), color=INK, width=1.1)
    step(c, 4.1, 8.45, 1)
    words(c, 7.9, 8.6, "carbamoyl phosphate", pos="right")
    tail(c, (1.7, 5.6), "ornithine", B)
    words(c, 1.9, 5.0, "ornithine")
    tail(c, (8.9, 5.6), "citrulline", B, [(5, NITROGEN)])
    words(c, 11.6, 5.35, "citrulline")
    c.arrow((3.0, 5.85), (8.3, 5.85), color=INK, width=1.3)
    step(c, 5.65, 5.85, 2)
    c.path([(6.0, 7.2), (6.0, 6.6), (6.4, 5.95)], color=METAL, width=1.1)
    c.arrow((6.6, 5.85), (7.3, 6.6), color=METAL, width=1.1)
    c.text((7.4, 6.75), r"$\mathrm{P_i}$", gap=0)
    tail(c, (7.6, 1.9), "argininosuccinate", B, [(4, NITROGEN), (5, SECOND)])
    words(c, 8.2, 0.45, "argininosuccinate")
    c.arrow((9.6, 4.75), (9.6, 3.15), color=INK, width=1.3)
    step(c, 9.6, 3.98, 3)
    lines(c, 10.1, 4.2, ["+ aspartate", r"ATP $\to$ AMP + PP$_\mathrm{i}$"], pos="right")
    tail(c, (1.7, 1.9), "arginine", B, [(4, NITROGEN), (5, SECOND)])
    words(c, 2.2, 0.55, "arginine")
    c.arrow((7.0, 2.05), (4.2, 2.05), color=INK, width=1.3)
    step(c, 5.6, 2.05, 4)
    words(c, 5.6, 1.45, "fumarate leaves")
    c.arrow((2.0, 2.75), (2.0, 4.65), color=INK, width=1.3)
    step(c, 2.0, 3.65, 5)
    words(c, 1.6, 3.2, r"$\mathrm{H_2O}$", pos="left")
    molecule(c, (4.0, 3.75), "NC(=O)N", [(0, 0), (1, 0.5), (1, 1.5), (2, 0)], B, [(1, NITROGEN), (4, SECOND)])
    c.arrow((2.3, 3.75), (3.45, 3.9), color=INK, width=1.1)
    words(c, 5.6, 4.25, "urea", pos="right")
