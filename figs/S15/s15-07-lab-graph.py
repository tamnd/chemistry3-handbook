"""S15, Chapter 7, fig:run-lab-graph. The line of the sum with the invented points of one run."""

from _s15 import page
from _s15_07 import Axes, corner, gas, plus

from chb.figlib import FULL, figure

POINTS = ((1, 0.46), (2, 0.98), (3, 1.51), (4, 1.77), (5, 1.78))      # invented: 0.05 to 0.08 g under the line, the gas that stays in the liquid
assert all(0.05 < gas(g) - m < 0.08 for g, m in POINTS)


@figure("s15-07-lab-graph", size=(FULL, 2.75), kind="graph",
        alt="A graph of the grams of CO2 against the grams of soda. The line of the sum has its corner at 3.51 g and 1.84 g. Five invented points as small crosses lie a little under it: 0.46, 0.98, 1.51, 1.77 and 1.78 g.")
def f(c):
    page(c, FULL, 2.75)
    ax = Axes(c, 1.6, 1.15, 10.5, 5.0, 5, 2, 0.5, 0.1, 1, 0.5)
    corner(c, ax)
    for p in POINTS:
        plus(c, *ax.at(*p), 0.12)
    c.text(ax.at(1.75, 0.42), "crosses: an invented run", pos="right", halo=True)
