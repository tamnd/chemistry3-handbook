"""F4, Chapter 4, fig:cpx-problem-gallery. Five complexes to name."""

from _f4_complex import ACROSS, brackets, octahedron, page, square

from chb.figlib import FULL, figure

COLOURS = "real"
W, C, N, X = "H2O", "Cl", "NH3", "CN"
SIX = ((1.95, "Cr", (W,) * 6, "3+"), (10.75, "Pt", (N, N, C, C, C, C), ""))
LOW = ((3.6, "Fe", (X,) * 6, "3-"), (9.2, "Cr", (C, W, W, C, W, W), "+"))
assert ACROSS[0] == 1 and ACROSS[0] != 3          # the ammonias are trans, and the two chlorines of the last one are cis


@figure("f4-04-problem-name-gallery", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Five complexes in square brackets. 1: chromium with six waters, charge 3 plus. 2: platinum with three ammonias and "
            "one bromine on a square, charge plus. 3: platinum with ammonia above and below and four chlorines in the belt, no "
            "charge. 4: iron with six cyanides, charge 3 minus. 5: chromium with four waters and two chlorines that are "
            "neighbours, charge plus.")
def problem_name_gallery(c):
    page(c, FULL, 3.6)
    top, low, s = 6.85, 2.15, 1.15
    k = {1.95: 1, 10.75: 3, 3.6: 4, 9.2: 5}
    for y, row in ((top, SIX), (low, LOW)):
        for x, metal, ligands, charge in row:
            octahedron(c, x + 0.4, y, metal, ligands, s=s, r=0.37, m=0.31)
            brackets(c, x + 0.4, y, charge, w=1.55, h=1.7)
            c.text((x + 0.4 - 1.95, y + 1.5), rf"\textbf{{{k[x]}}}")
    square(c, 6.75, top, "Pt", (N, "Br", N, N), s=1.15, r=0.37, m=0.31)
    brackets(c, 6.75, top, "+", w=1.45, h=1.7)
    c.text((6.75 - 1.85, top + 1.5), r"\textbf{2}")
