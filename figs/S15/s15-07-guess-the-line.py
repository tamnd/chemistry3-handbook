"""S15, Chapter 7, fig:run-guess-the-line. Empty axes for a guess: grams of gas from one to five grams of baking soda."""

from _s15 import page
from _s15_07 import Axes, dot

from chb.figlib import FULL, figure


@figure("s15-07-guess-the-line", size=(FULL, 2.6), kind="graph",
        alt="Empty axes on squared ground. To the right the grams of baking soda from 0 to 5, up the grams of CO2 from 0 to 3. Only the point at zero is there. A note says: no soda, no gas.")
def f(c):
    page(c, FULL, 2.6)
    ax = Axes(c, 1.6, 1.15, 10.5, 4.7, 5, 3, 0.5, 0.5, 1, 1, digits=0)
    dot(c, *ax.at(0, 0))
    c.arrow(ax.at(0.62, 0.62), ax.at(0.05, 0.06), color="muted", width=0.8)
    c.text(ax.at(0.62, 0.7), "no soda, no gas", pos="right", color="mutedtext")
