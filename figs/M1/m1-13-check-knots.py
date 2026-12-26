"""M1, Chapter 13, fig:hrd-check-knots. Four samples with the place of the glass transition and the ties."""

from _m1_13 import page

from chb.figlib import FULL, figure
from chb.figlib import table


@figure("m1-13-check-knots", size=(FULL * 0.95, 1.9), kind="drawing",
        alt="Four rows. P: above the glass transition, 150 units between two ties. Q: above, 2 units. R: below the glass transition, 150 units. S: above, no ties.")
def knots(c):
    page(c, FULL * 0.95, 1.9)
    table.Table(c, [["P", "yes", "150"], ["Q", "yes", "2"], ["R", "no", "150"], ["S", "yes", "there are no ties"]],
                head=["sample", "above the glass transition?", "units between two ties"], widths=(2.2, 5.0, 4.8), height=0.85, at=(0.45, 4.55))
