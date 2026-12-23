"""S15, Chapter 7, fig:run-data-lab-corner. The eleven invented points of the data lab."""

from _s15 import page
from _s15_07 import Axes, plus

from chb.figlib import FULL, figure

POINTS = ((0.0, 0.01), (0.5, 0.28), (1.0, 0.49), (1.5, 0.80), (2.0, 1.08), (2.5, 1.29), (3.0, 1.43), (3.5, 1.49), (4.0, 1.46), (4.5, 1.50), (5.0, 1.45))      # invented


@figure("s15-07-data-lab-corner", size=(FULL, 3.0), kind="graph",
        alt="Eleven crosses on squared ground. To the right the grams of soda from 0 to 5, up the grams of CO2 from 0 to 2. The first six points go up near a line through zero. The last five lie near 1.5 g.")
def f(c):
    page(c, FULL, 3.0)
    ax = Axes(c, 1.6, 1.15, 10.5, 5.65, 5, 2, 0.25, 0.1, 1, 0.5)
    for p in POINTS:
        plus(c, *ax.at(*p), 0.12)
