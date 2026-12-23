"""S15, Chapter 7, fig:run-check-read-corner. The line of the gas for another vinegar, with its corner at 3.0 g."""

from _s15 import page
from _s15_07 import MASS, Axes, corner

from chb.figlib import FULL, figure

ACID = 3.0 / MASS["NaHCO3"]
assert f"{ACID * MASS['CO2']:.2f}" == "1.57"


@figure("s15-07-check-read-corner", size=(FULL, 2.55), kind="graph",
        alt="A graph on squared ground. To the right the grams of soda from 0 to 5, up the grams of CO2 from 0 to 2. The line goes up from zero to 3.0 g of soda and about 1.6 g of gas, and then it is flat.")
def f(c):
    page(c, FULL, 2.55)
    ax = Axes(c, 1.6, 1.15, 10.5, 4.6, 5, 2, 0.5, 0.2, 1, 0.4)
    corner(c, ax, ACID)
