"""S14, Chapter 12, fig:des-problem-unknown-graph. Three heating curves without names."""

from _s14_12 import page
from _s14_12_curves import draw

from chb.figlib import FULL, figure


@figure("s14-12-problem-unknown-graph", size=(FULL, 2.1), kind="graph",
        alt="Three graphs of temperature against time. In graph 1 the line has two flat pieces, at 80 and at 218 degrees Celsius. In graph 2 it has one flat piece at 801 degrees. In graph 3 the "
            "line rises all the way without a flat piece; near 100 degrees it bends a little.")
def curves(c):
    page(c, FULL, 2.1)
    draw(c, names=False)
