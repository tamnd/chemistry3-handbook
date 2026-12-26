"""P7, Chapter 8, fig:wal-check-protein-bag. Four bags with small holes, for question 2."""

import math

from _p7 import STRUT, liquid, page, vessel
from _p7_08 import FAT, donnan, fixed

from chb.figlib import FULL, figure

# A and B: the same large ion with minus charges, 0.1 mol/L of them; the chloride inside for one outside
RARE = [round(donnan(-0.1, s)[2] / s, 2) for s in (0.1, 0.01)]
assert RARE == [0.62, 0.1] and donnan(0.1, 0.1)[2] > 0.1


@figure("p7-08-check-protein-bag", size=(FULL, 2.6), kind="drawing",
        alt="Four glasses A to D, each with salt water and a bag with small holes. In A and in B the bag holds a large ion with minus charges; the salt outside "
            "is 0.1 moles per litre in A and 0.01 in B. In C the large ion has plus charges, with 0.1 outside. In D the large molecule has no charge, "
            "with 0.1 outside.")
def bags(c):
    page(c, FULL, 2.6)
    for k, (letter, charge, salt) in enumerate((("A", -1, "0.1 mol/L"), ("B", -1, "0.01 mol/L"), ("C", 1, "0.1 mol/L"), ("D", 0, "0.1 mol/L"))):
        x, y = 1.75 + 3.33 * k, 3.45
        liquid(c, x - 1.45, 1.5, x + 1.45, 5.2, 0.92 if letter == "B" else 0.86)
        vessel(c, x - 1.45, 1.5, x + 1.45, 5.6)
        c.circle((x, y), 1.1, color="ink", width=1.6, dash="dotted", fill="white")
        c.circle((x, y), 0.55, color=FAT, width=1.0, fill="black!8")
        for j in range(5 if charge else 0):
            a = math.radians(90 + 72 * j)
            fixed(c, x + 0.55 * math.cos(a), y + 0.55 * math.sin(a), 0.13, charge > 0)
        c.text((x, 6.05), r"\textbf{" + letter + "}")
        c.text((x, 0.95), STRUT + salt)
        c.text((x, 0.4), STRUT + {-1: "minus", 1: "plus", 0: "no charge"}[charge], color="mutedtext")
