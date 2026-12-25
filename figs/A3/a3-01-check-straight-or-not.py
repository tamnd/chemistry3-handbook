"""A3, Chapter 1, fig:ins-check-straight. Eight solutions with their readings, for the check question."""

from _a3 import page
from _a3_01 import dots, plot
from chb.figlib import FULL, figure

POINTS = ((2, 0.13), (4, 0.23), (6, 0.34), (8, 0.44), (10, 0.55), (12, 0.60), (16, 0.67), (20, 0.67))


@figure("a3-01-check-straight-or-not", size=(FULL, 2.35), kind="graph",
        alt="Eight points of a reading against a concentration in milligrams in a litre: 2 and 0.13, 4 and 0.23, 6 and 0.34, 8 and 0.44, 10 and 0.55, 12 and 0.60, "
            "16 and 0.67, 20 and 0.67.")
def points(c):
    page(c, FULL, 2.35)
    f = plot(c, (1.4, 1.35, 12.6, 5.0), (0, 22), (0, 0.8), range(0, 21, 4), (0, 0.2, 0.4, 0.6, 0.8), "concentration, mg/L", "reading")
    dots(f, [x for x, _ in POINTS], [y for _, y in POINTS], r=0.11)
