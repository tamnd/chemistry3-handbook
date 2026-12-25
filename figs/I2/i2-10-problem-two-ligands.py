"""I2, Chapter 10, fig:stb-two-ligands, for @exr:stb-two-ligands. Two ammonia, or one en, at nickel(II). The four other places hold water."""
from _i2 import STRUT, page
from _i2_complex import bridge, octahedron

from chb.figlib import FULL, figure

H = 2.7


@figure("i2-10-problem-two-ligands", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two nickel ions, each with six neighbours, four of them water. The left one has two ammonia molecules next to each other. The right one "
            "has two nitrogen atoms at the same places, and a bow joins them.")
def two(c):
    page(c, FULL, H)
    octahedron(c, 3.4, 3.65, "Ni", ["NH3", "H2O", "H2O", "NH3", "H2O", "H2O"], s=1.75, r=0.44)
    at = octahedron(c, 10.0, 3.65, "Ni", ["N", "H2O", "H2O", "N", "H2O", "H2O"], s=1.75, r=0.44)
    bridge(c, at[0], at[3], (10.0, 3.65), r=0.44, bulge=2.0)
    c.text((3.4, 0.75), STRUT + "two molecules", gap=0)
    c.text((10.0, 0.75), STRUT + "one molecule", gap=0)
    c.label((3.4, 0.25), r"\log \beta_2 = 4.89", pos="center", gap=0, color="mutedtext")
    c.label((10.0, 0.25), r"\log K_1 = 7.32", pos="center", gap=0, color="mutedtext")
