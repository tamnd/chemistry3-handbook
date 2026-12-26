"""M1, Chapter 11, fig:tac-three-views. Polypropylene in three views: a cap, a chain that winds, and the formula in brackets."""

import math

from _m1_11 import GREY, UP, ball_chain, helix_atoms, page, panel, tint, unit, words
from chb.figlib import FULL, figure, molecules


@figure("m1-11-three-views-polypropylene", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Three panels. Left: a screw cap of a bottle. Middle: a chain that winds like a stair, with a blue group at each second corner. Right: two carbon atoms between brackets with the group CH3 above.")
def three_views_polypropylene(c):
    page(c, FULL, 2.5)
    for x0, x1, title in ((0.1, 3.3, "what you see"), (3.55, 9.1, "what is in it"), (9.35, 13.35, "what we write")):
        panel(c, x0, 0.1, x1, 5.55, k=0.97)
        words(c, x0 + 0.05, 5.95, title, pos="right")
    c.polygon([(0.75, 1.9), (2.65, 1.9), (2.55, 3.5), (0.85, 3.5)], fill=tint(UP, 0.55), color=UP, width=1.3)
    c.path([(0.85 + 0.85 * (1 - math.cos(math.radians(a))), 3.5 + 0.35 * math.sin(math.radians(a))) for a in range(0, 361, 10)], closed=True, fill=tint(UP, 0.75), color=UP, width=1.3)
    for k in range(1, 9):
        c.segment((0.75 + 0.21 * k, 2.0), (0.85 + 0.189 * k, 3.1), color=UP, width=0.9)
    words(c, 1.7, 0.65, "a cap")
    atoms, bonds, _ = helix_atoms(8)
    ball_chain(c, atoms, bonds, (6.32, 3.0), turn=20, tilt=8, scale=0.3)
    words(c, 6.32, 0.65, "blue: the methyl groups", colour=UP)
    unit(c, molecules.structure("structures/propene.yaml"), (11.2, 2.75), bond=0.75)
    words(c, 11.35, 0.65, "no word of a side", colour=GREY)
