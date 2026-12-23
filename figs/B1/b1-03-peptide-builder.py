"""B1, Chapter 3, fig:ami-builder. Three chains of three and their curves: the still picture of the moving figure peptide-builder."""

import numpy as np
from _b1 import GROUPS, chain, page
from _b1_03 import graph
from _b1_numbers import GROUP, charge, isoelectric

from chb.figlib import FULL, figure

CHAINS = ((("Asp", "Ser", "Glu"), "minus", 3.2), (("Ala", "His", "Gly"), "ink", 5.9), (("Lys", "Val", "Arg"), "plus", 11.4))


@figure("b1-03-peptide-builder", size=(FULL, 3.0), kind="graph",
        alt="At the left three chains of three beads: Asp-Ser-Glu, Ala-His-Gly and Lys-Val-Arg. At the right their mean charge against the pH. The first "
            "goes from plus 1 to minus 3 and is zero near pH 3.5. The second goes from plus 2 to minus 1 and is zero near pH 7.3. The third goes "
            "from plus 3 to minus 1 and is zero near pH 11.4.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 5.6, 1.35, 7.4, 5.3, (0, 14), (-3.3, 3.3), range(0, 15, 2), range(-3, 4), "pH", "mean charge",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    for k, (names, colour, _) in enumerate(CHAINS):
        ink = GROUPS.get(colour, colour)
        y = 5.9 - 1.9 * k
        c.segment((0.35, y - 0.95), (0.95, y - 0.95), color=ink, width=2.0, dash=("dashed", "solid", "dash dot")[k])
        p = isoelectric(names)
        c.text((1.05, y - 0.95), f"zero at pH {p:.1f}", pos="right", color="mutedtext", gap=2)
        chain(c, [(0.8 + 1.4 * j, y) for j in range(3)], [GROUP[n] for n in names], r=0.22)
        for j, n in enumerate(names):
            c.text((0.8 + 1.4 * j, y - 0.24), n, pos="below", gap=2)
        c.path([at(x, charge(names, x)) for x in np.linspace(0, 14, 281)], color=ink, width=1.8, dash=("dashed", "solid", "dash dot")[k])
        c.circle(at(p, 0), 0.1, n=30, fill="white", color=ink, width=1.5)
