"""B1, Chapter 4, fig:pep-join. Glycine and alanine lose one water and become Gly-Ala."""

from _b1 import MINUS, PLUS, STRUT, page, tint
from _b1_03 import CUT, _go, bond, write
from chb.figlib import FULL, figure

PALE = tint("#0369A1", 0.8)


def left(c, x, y, acid=True):
    """⁺H₃N-CH₂-C(=O)-, with its N at (x, y). Gives the place of the C."""
    a, k = (x + 1.1, y), (x + 2.2, y)
    bond(c, (x, y), a, 1, (CUT, CUT))
    bond(c, a, k, 1, (CUT, CUT))
    write(c, (x, y), "NH3+", True)
    for s in (90, 270):
        bond(c, a, _go(a, s, 0.75), 1, (CUT, CUT))
        write(c, _go(a, s, 0.75), "H")
    write(c, a, "C")
    bond(c, k, _go(k, 90, 0.8), 2, (CUT, CUT))
    write(c, _go(k, 90, 0.8), "O")
    write(c, k, "C")
    return k


def right(c, x, y):
    """-CH(CH₃)-COO⁻ from the N at (x, y) on."""
    a = (x + 1.1, y)
    bond(c, (x, y), a, 1, (CUT, CUT))
    write(c, a, "C")
    bond(c, a, _go(a, 90, 0.75), 1, (CUT, CUT))
    write(c, _go(a, 90, 0.75), "CH3")
    bond(c, a, _go(a, 270, 0.75), 1, (CUT, CUT))
    write(c, _go(a, 270, 0.75), "H")
    bond(c, a, (x + 2.2, y), 1, (CUT, CUT))
    write(c, (x + 2.2, y), "COO-")


@figure("b1-04-join-two", size=(FULL, 2.9), kind="mechanism",
        alt="Above, glycine and alanine side by side: the end O- of glycine and two of the three H on the nitrogen of alanine lie in one pale ring. An arrow goes "
            "down. Below, one molecule: NH3+, CH2, C=O, then the new bond to N-H, CH with CH3, COO-. Beside it stands the water, made of the "
            "O and the two H of the ring. The atoms are 10 and 13 above, 20 and 3 below.")
def draw(c):
    page(c, FULL, 2.9)
    y = 5.75
    k = left(c, 1.6, y)
    n = (7.55, y)
    c.rounded_rect(4.45, y - 1.0, 7.15, y + 0.32, 0.28, fill=PALE, color="#0369A1", width=0.9)
    o = (k[0] + 1.0, y)
    bond(c, k, o, 1, (CUT, CUT))
    write(c, o, "O")
    c.label((o[0] + 0.23, y + 0.17), "-", pos="center", color=MINUS)
    write(c, n, "N")
    c.label((n[0] + 0.2, y + 0.24), "+", pos="center", color=PLUS)
    bond(c, n, _go(n, 90, 0.75), 1, (CUT, CUT))
    write(c, _go(n, 90, 0.75), "H")
    for q in ((6.75, y), (6.85, y - 0.6)):
        bond(c, n, q, 1, (CUT, CUT))
        write(c, q, "H")
    right(c, *n)
    c.text((2.4, y - 1.45), STRUT + "glycine, 10 atoms", color="mutedtext")
    c.text((9.3, y - 1.45), STRUT + "alanine, 13 atoms", color="mutedtext")
    c.arrow((5.9, y - 1.25), (5.9, y - 2.15), width=1.4)
    y = 1.9
    k = left(c, 2.6, y)
    n = (k[0] + 1.25, y)
    c.circle(((k[0] + n[0]) / 2, y), 0.36, n=48, fill="#FEF08A", color=None)
    bond(c, k, n, 1, (CUT, CUT), width=1.8)
    write(c, n, "N")
    bond(c, n, _go(n, 270, 0.75), 1, (CUT, CUT))
    write(c, _go(n, 270, 0.75), "H")
    right(c, *n)
    w = (11.7, y)
    c.circle((w[0], w[1] - 0.05), 0.75, n=60, fill=PALE, color="#0369A1", width=0.9)
    for s in (-1, 1):
        q = (w[0] + 0.42 * s, w[1] - 0.33)
        bond(c, w, q, 1, (0.14, 0.14))
        write(c, q, "H")
    write(c, w, "O")
    c.text((9.95, y), "+")
    c.text((5.2, 0.4), STRUT + "Gly-Ala, 20 atoms", color="mutedtext")
    c.text((11.7, 0.4), STRUT + "water, 3 atoms", color="mutedtext")
