"""B1, Chapter 7, fig:enz-triad. The catalytic triad of chymotrypsin before the first act, with the job of each part."""

from _b1 import MINUS, POLAR, PROTEIN, STRUT, page
from _b1_07 import scene
from chb.figlib import FULL, figure


@figure("b1-07-triad-in-place", size=(FULL, 2.3), kind="mechanism",
        alt="The pocket of chymotrypsin at pH 7.4. From left to right: the amide R-CO-NH-R' with the oxygen of its C=O under two N-H groups of the "
            "backbone, the OH of Ser 195, the five-membered ring of His 57 with a free pair towards this OH, and the negative acid group of Asp 102 on the "
            "other side of the ring. Dotted lines from the OH to the ring and from the ring to the acid group.")
def draw(c):
    page(c, FULL, 2.3)
    scene(c, 0.2, 0.55, "S0")
    for y, word, job, colour in ((4.75, "two N-H groups", "hold the oxygen of the C=O", PROTEIN), (3.65, "serine", "attacks the carbon of the C=O", POLAR),
                                 (2.55, "histidine", "takes the H and gives it on", POLAR), (1.45, "aspartate", "holds the histidine in its turn", MINUS)):
        c.text((8.0, y), STRUT + word, pos="right", color=colour, gap=0)
        c.text((8.0, y - 0.45), STRUT + job, pos="right", gap=0)
    c.text((2.55, 1.1), STRUT + "the link that will be cut", pos="right", gap=0)
    c.arrow((2.95, 1.4), (1.78, 2.9), color="ink", width=1.1)
