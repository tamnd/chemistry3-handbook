"""B1, Chapter 7, fig:enz-attack. Act 1 of the catalytic triad: the oxygen of serine attacks the C=O."""

from _b1 import STRUT, page
from _b1_07 import scene
from chb.figlib import FULL, figure


@figure("b1-07-triad-attack", size=(FULL, 2.25), kind="mechanism",
        alt="Two drawings of the pocket. Left: the amide R-CO-NH-R' beside the OH of serine, with four curved arrows: from the pair "
            "of the ring nitrogen of histidine to the H of serine, from the O-H bond to the oxygen, from a pair of this oxygen to "
            "the carbon, and from the C=O bond up to its oxygen. Right: the carbon has four single bonds, the upper oxygen has a "
            "minus and lies under two N-H groups, and histidine has a plus.")
def draw(c):
    page(c, FULL, 2.25)
    scene(c, -0.25, 0.5, "S0", arrows=True)
    scene(c, 6.9, 0.5, "S1")
    c.arrow((6.35, 0.3), (7.0, 0.3), color="ink", width=1.3)
    c.text((3.1, 0.3), STRUT + "act 1: serine attacks")
    c.text((10.35, 0.3), STRUT + "a short stop, minus above, plus on histidine")
