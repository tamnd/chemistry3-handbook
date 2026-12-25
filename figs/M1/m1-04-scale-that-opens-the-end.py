"""M1, Chapter 4, fig:stg-scale-that-opens-the-end. The mean length against the free ends on two scales in factors of ten."""

import math

from _m1_04 import ONE, dot, graph, length, page, words

from chb.figlib import FULL, figure


@figure("m1-04-scale-that-opens-the-end", size=(FULL, 2.9), kind="graph",
        alt="The mean length from 1 to 1000 units against the free ends from 100 percent on the left to 0.1 percent on the right. Both scales go in factors of ten. The graph is a straight line that "
            "rises. Marks stand at 10 units for 10 percent, 20 units for 5 percent, 200 units for 0.5 percent.")
def scale(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 3), (0, 3), (1.4, 1.25, 12.6, 6.45), range(4), range(4), "free ends, percent of all ends", "mean length, units",
              xl=["100", "10", "1", "0.1"], yl=["1", "10", "100", "1000"])
    c.path([f(0, 0), f(3, 3)], color="accent", width=1.8)
    for left in (0.1, 0.05, 0.005):
        x = length(1 - left)
        dot(c, f(-math.log10(left), math.log10(x)), colour=ONE, r=0.1)
        words(c, *f(-math.log10(left), math.log10(x)), rf"{x:.0f} units, {100 * left:g} \% free", pos="below right", gap=5)
