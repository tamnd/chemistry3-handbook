"""B1, Chapter 3, fig:ami-add. The five groups of His-Glu-Lys-Ala and their sum."""

import numpy as np
from _b1 import GROUPS, STRUT, page
from _b1_03 import graph
from _b1_numbers import CHAIN, PLUS_WHEN_FULL, charge, with_proton

from chb.figlib import FULL, figure

PEPTIDE = ["His", "Glu", "Lys", "Ala"]
SHOW = (("Lys", "Lys", 8.3), ("amino end", "amino end", 6.15), ("His", "His", 4.6), ("Glu", "Glu", 5.9), ("acid end", "acid end", 2.15))


@figure("b1-03-shares-that-add", size=(FULL, 3.3), kind="graph",
        alt="Two graphs against the pH from 0 to 14. In the upper graph three curves go from plus one to zero, with their middles at 6.54 for His, 8.00 "
            "for the amino end and 10.40 for Lys, and two curves go from zero to minus one, with their middles at 3.67 for the acid end and 4.25 "
            "for Glu. In the lower graph their sum goes from plus three to minus two.")
def draw(c):
    page(c, FULL, 3.3)
    ph = np.linspace(0, 14, 281)
    top = graph(c, 1.35, 4.65, 11.6, 3.1, (0, 14), (-1, 1), (), (-1, 0, 1), "", "each group", fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    low = graph(c, 1.35, 1.3, 11.6, 2.5, (0, 14), (-2, 3), range(0, 15, 2), (-2, 0, 3), "pH", "their sum", fy=lambda v: f"${v:+d}$" if v else "$0$",
                zero=True)
    total = 0
    for name, _, _ in SHOW:
        plus = name in (*PLUS_WHEN_FULL, "amino end")
        z = with_proton(ph, CHAIN[name]) - (0 if plus else 1)
        total = total + z
        c.path([top(x, y) for x, y in zip(ph, z)], color=GROUPS["plus" if plus else "minus"], width=1.5)
    assert np.allclose(total, [charge(PEPTIDE, x) for x in ph])
    for x, y, words, pos, colour in ((10.55, 0.55, "Lys", "right", "plus"), (8.62, 0.33, "amino end", "right", "plus"),
                                     (6.35, 0.55, "His", "left", "plus"), (4.55, -0.55, "Glu", "right", "minus"), (3.35, -0.45, "acid end", "left", "minus")):
        c.text(top(x, y), STRUT + words, pos=pos, color=GROUPS[colour], gap=3)
    c.path([low(x, y) for x, y in zip(ph, total)], color="accent", width=2.0)
