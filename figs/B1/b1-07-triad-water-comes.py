"""B1, Chapter 7, fig:enz-water-comes. Act 3 of the catalytic triad: water attacks the ester."""

from _b1 import STRUT, page
from _b1_07 import scene
from chb.figlib import FULL, figure


@figure("b1-07-triad-water-comes", size=(FULL, 2.25), kind="mechanism",
        alt="Two drawings of the pocket. Left: the ester on serine and a molecule of water, its oxygen marked with a star, with "
            "four curved arrows: from the pair of the ring nitrogen to an H of water, from this O-H bond to the oxygen, from a pair "
            "of the oxygen to the carbon, and from the C=O bond up to its oxygen. Right: the carbon has four single bonds, one of "
            "them to the oxygen with the star, the upper oxygen has a minus, and histidine has a plus.")
def draw(c):
    page(c, FULL, 2.25)
    scene(c, -0.25, 0.5, "S3", arrows=True)
    scene(c, 6.9, 0.5, "S4")
    c.arrow((6.35, 0.3), (7.0, 0.3), color="ink", width=1.3)
    c.text((3.1, 0.3), STRUT + "act 3: water attacks")
    c.text((10.35, 0.3), STRUT + "the second short stop")
