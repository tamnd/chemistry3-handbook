"""B1, Chapter 3, fig:ami-problem-curve. The curve of Lys-Gly-His, without its name."""

import numpy as np
from _b1 import page
from _b1_03 import graph
from _b1_numbers import charge, isoelectric

from chb.figlib import WIDE, figure

SECRET = ["Lys", "Gly", "His"]


@figure("b1-03-problem-charge-curve", size=(WIDE, 2.6), kind="graph",
        alt="A curve of the mean charge of an unknown chain against the pH from 0 to 14. It begins at plus 3, falls in steps, crosses zero a little "
            "above pH 9 and ends at minus 1.")
def draw(c):
    page(c, WIDE, 2.6)
    assert round(isoelectric(SECRET), 1) == 9.2 and round(charge(SECRET, 0)) == 3 and round(charge(SECRET, 14)) == -1
    at = graph(c, 1.3, 1.35, 9.0, 4.3, (0, 14), (-2.3, 3.4), range(0, 15), range(-2, 4), "pH", "mean charge",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    c.path([at(x, charge(SECRET, x)) for x in np.linspace(0, 14, 281)], color="accent", width=2.0)
