"""Q2, Chapter 7, fig:cnf-two-bonds. Shapes 4 and 2 of our list, which are shape I and shape IIa. Places by GFN2-xTB, data/Q2/alanine-shapes; the lengths are measured (blanco2004)."""
from _q2_07 import FULL, GREY, HYBRID, dist, alanine, figure, lines, page, with_bonds, words


@figure("q2-07-two-bonds-to-hold", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="Two shapes of alanine as balls and sticks. In shape I two dashed lines go from the two hydrogen atoms of the nitrogen to one oxygen atom, with the lengths 2.70 and 2.88 angstroms. In shape IIa one dashed line goes from the hydrogen atom of the acid group to the nitrogen, with 1.96 angstroms.")
def hold(c):
    page(c, FULL, 2.75)
    a, b = alanine(4), alanine(2)
    assert (round(dist(a[6][1], a[4][1]), 2), round(dist(a[7][1], a[4][1]), 2), round(dist(b[12][1], b[0][1]), 2)) == (2.66, 2.8, 1.89)
    with_bonds(c, 4, (3.4, 3.8), scale=1.1, width=1.6)
    with_bonds(c, 2, (10.1, 3.8), scale=1.1, width=1.6)
    for x, name, say in ((3.4, "shape I", "2.70 and 2.88 Å"), (10.1, "shape IIa", "1.96 Å")):
        words(c, x, 6.6, name)
        words(c, x, 0.95, say, color=HYBRID)
    lines(c, 3.4, 0.45, "two long bonds N\u2013H to O", color=GREY)
    lines(c, 10.1, 0.45, "one short bond O\u2013H to N", color=GREY)
