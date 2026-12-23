"""S15, Chapter 4, fig:kar-solution-volume-boxes. The boxes of the problem, filled."""

from _s15 import page
from _s15_04 import volume_row

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.conserved({"N2": 4, "O2": 4}, {"NO": 8})
ch.conserved({"H2": 12, "N2": 4}, {"NH3": 8})


@figure("s15-04-solution-volume-boxes", size=(FULL, 2.3), kind="particles",
        alt="Two rows of boxes, each box one litre with four molecules. Upper row: a box with 4 N2 and a box with 4 O2 give two boxes with 4 NO each. Lower row: three boxes with 4 H2 each and a box with 4 N2 give two boxes with 4 NH3 each.")
def boxes(c):
    page(c, FULL, 2.3)
    volume_row(c, 3.25, ("N2", "O2"), "NO")
    volume_row(c, 0.45, ("H2", "H2", "H2", "N2"), "NH3")
