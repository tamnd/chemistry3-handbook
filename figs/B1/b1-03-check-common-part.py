"""B1, Chapter 3, fig:ami-check-common. Alanine, cysteine and aspartic acid, drawn in three directions, all in ink."""

from _b1 import page
from _b1_03 import amino

from chb.figlib import FULL, figure


@figure("b1-03-check-common-part", size=(FULL, 1.75), kind="structure",
        alt="Three structural formulas in dark ink, with the numbers 1 to 3. In formula 1 a carbon atom has NH3+ above, COO- below, "
            "H at the left and CH3 at the right. In formula 2 a carbon atom has NH3+ at the left, COO- at the right, H below, and above it a corner with SH. "
            "In formula 3 the carbon atom has COO- at the left, NH3+ at the right, H above, and below it a corner and a second carboxylate group.")
def draw(c):
    page(c, FULL, 1.75)
    amino(c, "Ala", 1.9, 2.2, turn=-90, plain=True, b=0.72)
    amino(c, "Cys", 6.5, 1.75, plain=True)
    amino(c, "Asp", 11.2, 2.75, turn=180, plain=True)
    for k, x in enumerate((0.45, 4.95, 9.35)):
        c.text((x, 4.05), str(k + 1), color="mutedtext")
