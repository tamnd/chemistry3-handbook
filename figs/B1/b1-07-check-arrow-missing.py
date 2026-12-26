"""B1, Chapter 7, fig:enz-check-arrow. Act 3 of the triad with one arrow left out, for a check question."""

from _b1 import page
from _b1_07 import scene
from chb.figlib import WIDE, figure


@figure("b1-07-check-arrow-missing", size=(WIDE, 2.0), kind="mechanism",
        alt="The pocket with the ester on serine and a molecule of water, whose oxygen is marked with a star. Three curved arrows are drawn: from the pair "
            "of the ring nitrogen to an H of water, from this O-H bond to the oxygen, and from a pair of the oxygen to the carbon.")
def draw(c):
    page(c, WIDE, 2.0)
    scene(c, (WIDE * 2.54 - 6.9) / 2, 0.05, "S3", arrows=True, leave=(0,))
