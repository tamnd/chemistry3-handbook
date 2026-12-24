"""B1, Chapter 4, fig:pep-bump-map. Which pairs of φ and ψ fit, for a residue with a side chain and for glycine, computed from distances."""

from _b1 import STRUT, page
from _b1_03 import bar
from _b1_04 import OUTER, USUAL, ramachandran
from chb.figlib import FULL, figure


@figure("b1-04-bump-map", size=(FULL, 3.15), kind="graph",
        alt="Two square maps with phi across and psi up, both from minus 180 to 180 degrees. Left, a residue with a carbon as its side chain: a large light "
            "area at the upper left with a dark middle, a second one at the left below the middle, and a small light spot at the right, near 60 and 40. "
            "The rest is white. Right, glycine: light and dark areas along the left and the right side and at the upper and lower corners, the same "
            "when the page is turned by half a turn. Only a band in the middle is white.")
def draw(c):
    page(c, FULL, 3.15)
    for x, kind, words in ((1.1, "side", "with a side chain"), (7.8, "glycine", "glycine")):
        ramachandran(c, x, 1.65, 5.3, kind)
        c.text((x + 5.3, 7.25), STRUT + words, pos="left", gap=0)
    for x, fill, words in ((3.2, USUAL, "fits with the usual limits"), (8.2, OUTER, "fits only with the outer limits")):
        bar(c, x, 0.2, 0.45, 0.3, "muted", fill, 0.6)
        c.text((x + 0.5, 0.35), STRUT + words, pos="right", color="mutedtext", gap=3)
