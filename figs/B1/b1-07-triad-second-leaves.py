"""B1, Chapter 7, fig:enz-second-leaves. Act 4 of the catalytic triad: the second piece leaves, and the enzyme is as before."""

from _b1 import STRUT, page
from _b1_07 import scene
from chb.figlib import FULL, figure


@figure("b1-07-triad-second-leaves", size=(FULL, 2.25), kind="mechanism",
        alt="Two drawings of the pocket. Left: the carbon with four single bonds, with four curved arrows: from a pair of the "
            "negative oxygen down to the C-O bond, from the bond between carbon and the oxygen of serine to this oxygen, from the "
            "pair of this oxygen to the H on histidine, and from this N-H bond to the ring nitrogen. Right: serine has its H again, "
            "histidine is without charge, and the piece R-COO- leaves with the starred oxygen.")
def draw(c):
    page(c, FULL, 2.25)
    scene(c, -0.25, 0.5, "S4", arrows=True)
    scene(c, 6.9, 0.5, "S5")
    c.arrow((6.35, 0.3), (7.0, 0.3), color="ink", width=1.3)
    c.text((3.1, 0.3), STRUT + "act 4: serine takes its H back")
    c.text((10.35, 0.3), STRUT + "the enzyme is as it was")
