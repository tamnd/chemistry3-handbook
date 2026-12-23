"""E1, Chapter 8, fig:lau-two-ends. One molecule of soap with its two ends, and a drop of butter fat with its coat of soap."""

from _e1 import page, surfactant, water
from _e1_08 import STRUT
from _e1_tails import coat

from chb.figlib import FULL, figure

COAT = 22


@figure("e1-08-two-ends", size=(FULL, 2.3), kind="particles",
        alt="Left: one soap molecule, a round head with a minus charge and a zigzag tail. Right: a drop of fat in water with 22 soap molecules "
            "round it, all tails in the fat and all heads in the water.")
def two_ends(c):
    page(c, FULL, 2.3)
    surfactant(c, (0.9, 3.3), 0, -1, 3.2, 0.32, corners=17, swing=0.13, width=1.8)
    c.text((0.9, 2.55), STRUT + "head:")
    c.text((0.9, 2.12), STRUT + "holds to water")
    c.text((3.2, 4.15), STRUT + "tail: water does not hold it well")
    c.text((3.2, 2.55), STRUT + "17 carbon atoms")
    c.text((2.6, 0.9), STRUT + "one molecule of soap", color="mutedtext")
    water(c, 6.1, 0.1, 13.4, 5.7, skin=False)
    coat(c, (9.3, 2.9), 1.75, COAT, -1, length=0.75, r=0.17)
    c.text((9.3, 2.9), STRUT + "fat", halo=True)
    c.text((12.35, 5.25), STRUT + "water")
