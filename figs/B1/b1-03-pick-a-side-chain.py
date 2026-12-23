"""B1, Chapter 3, fig:ami-pick. Serine in space: the still picture of the moving figure pick-a-side-chain."""

from _b1 import GROUPS, STRUT, page, tint
from _b1_03 import balls
from _b1_03_space import solid

from chb.figlib import WIDE, figure


@figure("b1-03-pick-a-side-chain", size=(WIDE, 2.5), kind="molecule-3d",
        alt="A model of serine with balls and sticks. The alpha carbon is in the middle. The nitrogen with three hydrogens is at the left, the carbon "
            "with two oxygens at the right, one hydrogen behind. The side chain, a carbon with two hydrogens and an OH, goes up and has a green ring "
            "round each ball.")
def draw(c):
    page(c, WIDE, 2.5)
    common, atoms, bonds = solid("Ser")
    green = tint(GROUPS["polar"], 0.45)
    balls(c, atoms, bonds, 5.0, 2.55, 14, 10, scale=1.05, shade={k: green for k in range(common, len(atoms))})
    c.text((8.6, 4.3), STRUT + "side chain", color=GROUPS["polar"])
    c.text((8.9, 0.75), STRUT + "common part")
