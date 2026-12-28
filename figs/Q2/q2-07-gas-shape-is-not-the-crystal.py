"""Q2, Chapter 7, fig:cnf-gas-crystal. The pair of charges between its neighbours, and the neutral molecule. The places are those of shape 4 (GFN2-xTB); on the left the hydrogen of the
acid group has moved to the nitrogen, with a bond of 1.03 angstroms."""
from _q2_07 import EXACT, FULL, GREY, HYBRID, alanine, dashes, figure, lines, molecule, np, page, tint, turned, with_bonds, words


def charge(c, x, y, sign, r=0.26):
    col = EXACT if sign == "+" else HYBRID
    c.circle((x, y), r, color=col, fill=tint(col, 0.8), width=1.0)
    words(c, x, y, sign, color=col)


@figure("q2-07-gas-shape-is-not-the-crystal", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="On the left, in the crystal, alanine with three hydrogen atoms at the nitrogen and none at the oxygen. The nitrogen side has a plus sign and the oxygen side a minus sign, and signs of the opposite charge of the neighbours stand around it. On the right, in the gas, one alanine molecule with no neighbour, and dashed lines between its own parts.")
def two(c):
    page(c, FULL, 2.75)
    a = alanine(4)
    n = np.array(a[0][1])
    u = [(np.array(a[i][1]) - n) / np.linalg.norm(np.array(a[i][1]) - n) for i in (1, 6, 7)]
    v = -sum(u)
    ion = a[:12] + [("H", tuple(n + 1.03 * v / np.linalg.norm(v)))]
    molecule(c, turned(ion, 0, 2, 3), (3.4, 3.6), scale=0.85, turn=-20, tilt=14)
    for x, y, s in ((0.5, 3.0, "−"), (0.9, 5.3, "−"), (1.0, 1.35, "−"), (6.2, 4.7, "+"), (6.3, 2.7, "+"), (5.2, 1.3, "+")):
        charge(c, x, y, s)
    charge(c, 1.75, 4.45, "+", 0.2)
    charge(c, 5.05, 4.35, "−", 0.2)
    dashes(c, (6.9, 0.9), (6.9, 5.9))
    with_bonds(c, 4, (10.2, 3.6), scale=0.85, turn=-20, tilt=14, ends=(0, 2, 3))
    words(c, 3.4, 6.55, "in the crystal")
    words(c, 10.2, 6.55, "in the gas")
    lines(c, 3.4, 0.4, "the neighbours hold the charges", color=GREY)
    lines(c, 10.2, 0.4, "its own parts hold each other", color=GREY)
