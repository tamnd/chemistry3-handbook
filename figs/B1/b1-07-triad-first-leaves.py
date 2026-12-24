"""B1, Chapter 7, fig:enz-first-leaves. Act 2 of the catalytic triad: the first piece leaves with its nitrogen."""

from _b1 import STRUT, page
from _b1_07 import scene
from chb.figlib import FULL, figure


@figure("b1-07-triad-first-leaves", size=(FULL, 2.25), kind="mechanism",
        alt="Two drawings of the pocket. Left: the carbon with four single bonds, with four curved arrows: from a pair of the "
            "negative oxygen down to the C-O bond, from the C-N bond to the nitrogen, from the pair of the nitrogen to the H on "
            "histidine, and from this N-H bond to the ring nitrogen. Right: the carbon is double bonded to its oxygen again and "
            "stays on the oxygen of serine, histidine is without charge, and the piece H2N-R' leaves.")
def draw(c):
    page(c, FULL, 2.25)
    scene(c, -0.25, 0.5, "S1", arrows=True)
    scene(c, 6.9, 0.5, "S2")
    c.arrow((6.35, 0.3), (7.0, 0.3), color="ink", width=1.3)
    c.text((3.1, 0.3), STRUT + "act 2: the nitrogen takes H and goes")
    c.text((10.35, 0.3), STRUT + "an ester stays on serine")
