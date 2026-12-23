"""E1, Chapter 5, fig:tea-caffeine-hand. Caffeine as balls and sticks, from the front and from the edge."""

from _e1_05 import lines, page, say

from chb.figlib import FULL, figure, molecules
from chb.figlib import models

MOL = molecules.structure("structures/caffeine.yaml")


@figure("e1-05-caffeine-in-your-hand", size=(FULL, 2.45), kind="molecule-3d",
        alt="Caffeine as balls and sticks. From the front the double ring lies open, with two red oxygen atoms and four blue nitrogen atoms. From the edge the same molecule is a flat "
            "line, and only hydrogen atoms stand above and below it.")
def hand(c):
    page(c, FULL, 2.45)
    models.molecule(c, MOL, turn=0, tilt=0, scale=0.62, at=(3.2, 3.3))
    models.molecule(c, MOL, turn=0, tilt=-90, scale=0.62, at=(9.7, 3.5))
    say(c, 3.2, 0.35, "from the front")
    say(c, 9.7, 0.35, "from the edge")
    lines(c, 9.7, 2.0, ("All atoms lie in one plane,", "but for two hydrogens", "of each methyl group."), colour="mutedtext")
