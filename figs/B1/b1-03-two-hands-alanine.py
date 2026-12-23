"""B1, Chapter 3, fig:ami-two-hands. L-alanine and D-alanine with a mirror between them: the still picture of two-hands-alanine."""

from _b1 import STRUT, page
from _b1_03 import balls
from _b1_03_space import solid

from chb.figlib import FULL, figure


@figure("b1-03-two-hands-alanine", size=(FULL, 2.4), kind="molecule-3d",
        alt="Two models of alanine with balls and sticks, L at the left and D at the right, with a dashed line for a mirror between them. Each has the "
            "alpha carbon in the middle, a CH3 group above, a nitrogen with three hydrogens, a carbon with two oxygens and one hydrogen. In "
            "the right model left and right are exchanged.")
def draw(c):
    page(c, FULL, 2.4)
    _, atoms, bonds = solid("Ala")
    mirror = [(s, -x, y, z) for s, x, y, z in atoms]
    balls(c, atoms, bonds, 3.2, 2.65, -14, 8, scale=0.9)
    balls(c, mirror, bonds, 10.26, 2.65, 14, 8, scale=0.9)
    c.segment((6.73, 0.4), (6.73, 5.6), color="mutedtext", width=1.3, dash="dashed")
    c.text((6.73, 5.8), STRUT + "mirror", color="mutedtext")
    c.text((3.2, 0.4), STRUT + "L-alanine")
    c.text((10.26, 0.4), STRUT + "D-alanine")
