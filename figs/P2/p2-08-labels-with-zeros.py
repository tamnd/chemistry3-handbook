"""P2, Chapter 8, fig:pro-labels-with-zeros. A label with a concentration, and the label that counts the zeros."""

import math

from _p2_08 import ACID, BASE

from chb.figlib import FULL, figure, tint

assert round(-math.log10(0.0038), 1) == 2.4 and round(-math.log10(0.0000000001)) == 10


@figure("p2-08-labels-with-zeros", size=(FULL, 2.0), kind="drawing",
        alt="Two bottles, each with a label. The bottle of vinegar says 0.0038 mol/L, and an arrow leads to a short label, pH 2.4. The bottle "
            "of soap in water says 0.0000000001 mol/L, and an arrow leads to a short label, pH 10.")
def labels_with_zeros(c):
    for x, name, colour, long, short in ((0.2, "vinegar", ACID, "0.0038", "2.4"), (10.8, "soap in water", BASE, "0.0000000001", "10")):
        c.path([(x, 0.2), (x + 5.4, 0.2), (x + 5.4, 5.2), (x + 3.4, 6.4), (x + 3.4, 7.3), (x + 2.0, 7.3), (x + 2.0, 6.4), (x, 5.2)], closed=True,
               fill=tint(colour, 0.85), width=1.1)
        c.polygon([(x + 0.3, 1.1), (x + 5.1, 1.1), (x + 5.1, 4.3), (x + 0.3, 4.3)], fill="white", width=0.8)
        c.text((x + 2.7, 3.6), name, pos="center")
        c.label((x + 2.7, 2.6), long, pos="center", color=colour)
        c.label((x + 2.7, 1.7), r"\mathrm{mol/L}", pos="center", size="footnotesize")
        c.arrow((x + 5.7, 2.7), (x + 6.7, 2.7), width=1.1)
        c.polygon([(x + 6.9, 1.9), (x + 9.5, 1.9), (x + 9.5, 3.5), (x + 6.9, 3.5)], fill="white", color=colour, width=1.3)
        c.label((x + 8.2, 2.7), rf"\mathrm{{pH}}\ {short}", pos="center", color=colour)
