"""B1, Chapter 4, fig:pep-problem-strange. Three residues of an invented protein on the map, with the border of the map for glycine."""

from _b1 import STRUT, page
from _b1_04 import bumps, ramachandran
from chb.figlib import WIDE, figure

POINTS = {"P": (-70, -35), "Q": (80, -150), "R": (0, 60)}


@figure("b1-04-problem-strange-region", size=(WIDE, 3.2), kind="graph",
        alt="The map for a residue with a side chain, with a thin line round the areas that are open for glycine. Point P at minus 70 and minus 35 is in a light "
            "area, close to a dark one. Point Q at 80 and minus 150 is in the white part but inside the line for glycine. Point R at 0 and 60 is in the white part and "
            "outside of the line.")
def draw(c):
    page(c, WIDE, 3.2)
    at = ramachandran(c, 1.3, 1.25, 6.1, "side", border="glycine")
    assert not bumps(*POINTS["P"]) and bumps(*POINTS["Q"]) and not bumps(*POINTS["Q"], glycine=True) and bumps(*POINTS["R"], glycine=True)
    for k, p in POINTS.items():
        c.circle(at(*p), 0.09, n=30, fill="ink", color="white", width=0.6)
        c.label(at(*p), rf"\mathrm{{{k}}}", pos="above right", gap=4)
    c.segment((7.75, 6.4), (8.3, 6.4), color="muted", width=0.8)
    c.text((8.3, 6.4), STRUT + "border for", pos="right", color="mutedtext", gap=3)
    c.text((8.3, 5.95), STRUT + "glycine", pos="right", color="mutedtext", gap=3)
