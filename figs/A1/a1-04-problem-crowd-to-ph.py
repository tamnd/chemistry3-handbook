"""A1, Chapter 4, the figure of the problem with a crowd of phosphate. 36 ions with one proton gone and 14 with two."""

import math

from _a1_04 import PHOS, PHOSPHORIC, STRUT, crowd, form, page

from chb.figlib import FULL, figure

N1, N2 = 36, 14
assert round(PHOSPHORIC[1] + math.log10(N2 / N1), 2) == 6.79


@figure("a1-04-problem-crowd-to-ph", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="A box with 50 dots in two shades: 36 light ones with the digit 1 and 14 dark ones with the digit 2. The key says that the digit 1 is H2PO4 with one minus "
            "charge and the digit 2 is HPO4 with two.")
def box(c):
    page(c, FULL, 2.1)
    c.path([(0.4, 0.3), (9.4, 0.3), (9.4, 5.0), (0.4, 5.0)], color="muted", width=1.0, closed=True, layer=0)
    crowd(c, (0.7, 0.6, 9.1, 4.7), (0, N1, N2), seed=21, apart=0.52, r=0.19)
    for y, k in ((3.3, 1), (2.3, 2)):
        form(c, 10.2, y, k, 0.19)
        c.text((10.6, y), STRUT + PHOS[k], pos="right")
