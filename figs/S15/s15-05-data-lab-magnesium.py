"""S15, Chapter 5, fig:pct-data-lab-magnesium. Empty axes from zero for the ten pieces of magnesium."""

from _s15 import page
from _s15_05 import axes

from chb.figlib import FULL, figure


@figure("s15-05-data-lab-magnesium", size=(FULL, 3.4), kind="graph",
        alt="Empty axes with a grid. To the right the mass of the metal from 0 to 0.40 g, up the mass of the oxide from 0 to 0.70 g. Both begin at zero.")
def f(c):
    page(c, FULL, 3.4)
    X, Y = lambda v: 1.6 + 27.5 * v, lambda m: 1.25 + 9.2 * m
    axes(c, X, Y, [0.05 * k for k in range(9)], [0.1 * k for k in range(8)], "mass of the metal, g", "mass of the oxide, g", xform=lambda v: f"{v:.2f}" if v else "0", yform=lambda v: f"{v:.1f}" if v else "0")
