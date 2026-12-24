"""F7, Chapter 2, fig:knd-error-axis. Allene from the side with one axis and two mirrors, and along its axis with the two others."""

from _f7 import WRONG, page
from _f7_01 import cross, hook
from _f7_02 import allene, along, show

from chb.figlib import WIDE, figure


@figure("f7-02-error-stopped-at-the-first-axis", size=(WIDE, 2.6), kind="molecule-3d",
        alt="Left, with a red cross: allene from the side with an upright half-turn axis and two orange mirrors, and the name C2v with a question mark. Right, with a green hook: the molecule along the axis, with two blue axes across, halfway between the two orange mirrors, and the name D2d.")
def stopped(c):
    page(c, WIDE, 2.6)
    show(c, allene(), (34, 22, 0.72, (2.7, 3.35)), [("a", (0, 1, 0), 2, 2.9), ("p", (1, 0, 0), 1.9), ("p", (0, 0, 1), 1.9)])
    cross(c, (0.45, 6.1))
    c.label((2.7, 0.4), r"\mathrm{C_{2v}}\;?", pos="center", color=WRONG)
    c.segment((5.4, 0.3), (5.4, 6.3), color="light", width=0.7)
    along(c, (8.05, 3.35), 1.2, (0, 180), (90, 270), lines=(45, 135), planes=(0, 90), ends=1.55)
    hook(c, (5.95, 6.1))
    c.label((8.05, 0.4), r"\mathrm{D_{2d}}", pos="center")
