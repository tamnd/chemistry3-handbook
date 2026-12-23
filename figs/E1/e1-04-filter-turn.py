"""E1, Chapter 4, fig:sun-filter-turn. Avobenzone as balls and sticks, from the front and from the edge."""

from _e1_04 import lines, page, say

from chb.figlib import FULL, figure, molecules
from chb.figlib import models

MOL = molecules.structure("structures/avobenzone-enol.yaml")


@figure("e1-04-filter-turn", size=(FULL, 2.9), kind="molecule-3d",
        alt="Avobenzone as balls and sticks. From the front it is long, with a ring at each end and two oxygen atoms in the bridge. From the edge the rings and the bridge lie nearly in one plane, and only "
            "the bushy end with its hydrogen atoms sticks out.")
def turn(c):
    page(c, FULL, 2.9)
    models.molecule(c, MOL, turn=0, tilt=0, scale=0.5, at=(4.9, 5.15))
    models.molecule(c, MOL, turn=0, tilt=-90, scale=0.5, at=(4.9, 1.75))
    lines(c, 11.3, 5.7, ("from the front",))
    lines(c, 11.3, 2.15, ("from the edge",))
    say(c, 11.3, 5.25, "two rings and a bridge", "mutedtext")
    say(c, 11.3, 1.7, "nearly flat", "mutedtext")
