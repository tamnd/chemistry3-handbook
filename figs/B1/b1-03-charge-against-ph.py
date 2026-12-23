"""B1, Chapter 3, fig:ami-charge. The mean charge of His-Glu-Lys-Ala against the pH."""

import numpy as np
from _b1 import page
from _b1_03 import graph, signed
from _b1_numbers import charge, isoelectric

from chb.figlib import WIDE, figure

PEPTIDE = ["His", "Glu", "Lys", "Ala"]


@figure("b1-03-charge-against-ph", size=(WIDE, 2.8), kind="graph",
        alt="A curve of the mean charge of His-Glu-Lys-Ala against the pH from 0 to 14. It falls in steps from plus 3 to minus 2. Marked points: plus "
            "3.00 at pH 1, plus 1.17 at pH 5, minus 0.94 at pH 9, minus 2.00 at pH 13, and an open ring where the curve crosses zero at pH 7.27.")
def draw(c):
    page(c, WIDE, 2.8)
    at = graph(c, 1.3, 1.35, 9.0, 4.7, (0, 14), (-2.4, 3.9), range(0, 15, 2), range(-2, 4), "pH", "mean charge",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    c.path([at(x, charge(PEPTIDE, x)) for x in np.linspace(0, 14, 281)], color="accent", width=2.0)
    for x, z in ((1, 3.00), (5, 1.17), (9, -0.94), (13, -2.00)):
        assert round(charge(PEPTIDE, x), 2) == z
        c.circle(at(x, z), 0.09, n=24, fill="accent", color=None)
        c.text(at(x, z), signed(z, 2), pos=45, gap=6)
    p = isoelectric(PEPTIDE)
    assert round(p, 2) == 7.27
    c.circle(at(p, 0), 0.12, n=30, fill="white", color="accent", width=1.6)
    c.text(at(p, 0), "zero at pH 7.27", pos=45, gap=7)
