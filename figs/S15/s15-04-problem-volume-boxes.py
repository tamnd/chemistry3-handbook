"""S15, Chapter 4, fig:kar-problem-volume-boxes. The litres of nitrogen monoxide and of ammonia, with empty boxes for the products."""

from _s15 import page
from _s15_04 import volume_row

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.conserved({"N2": 4, "O2": 4}, {"NO": 8})
ch.conserved({"H2": 12, "N2": 4}, {"NH3": 8})


@figure("s15-04-problem-volume-boxes", size=(FULL, 2.3), kind="particles",
        alt="Two rows of boxes, each box one litre with four molecules. Upper row: a box with 4 N2 and a box with 4 O2 give two empty boxes. Lower row: three boxes with 4 H2 each and a box with 4 N2 give two empty boxes.")
def boxes(c):
    page(c, FULL, 2.3)
    volume_row(c, 3.25, ("N2", "O2"), None)
    volume_row(c, 0.45, ("H2", "H2", "H2", "N2"), None)
