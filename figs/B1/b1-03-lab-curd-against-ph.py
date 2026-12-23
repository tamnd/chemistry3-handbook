"""B1, Chapter 3, fig:ami-lab-table. A sketch of the pH of milk against the spoons of vinegar. Nobody measured this curve."""

import numpy as np
from _b1 import STRUT, page, tint
from _b1_03 import bar, graph

from chb.figlib import WIDE, figure


@figure("b1-03-lab-curd-against-ph", size=(WIDE, 2.5), kind="graph",
        alt="A sketch: the pH of milk against the spoons of vinegar, with no numbers on the axis of the spoons. The line begins at pH 6.7, falls fast "
            "and then more slowly, and ends a little above pH 4. A band near pH 4.6 has the words: the clear liquid appears.")
def draw(c):
    page(c, WIDE, 2.5)
    at = graph(c, 1.3, 1.1, 9.0, 4.3, (0, 1), (4, 7), (), (4, 5, 6, 7), "spoons of vinegar", "pH", grid=False)
    (x0, y0), (x1, y1) = at(0, 4.45), at(1, 4.75)
    bar(c, x0, y0, x1 - x0, y1 - y0, None, tint("accent", 0.85))
    x = np.linspace(0, 1, 101)
    y = 4.15 + 2.55 * np.exp(-2.9 * x)
    assert abs(y[0] - 6.7) < 1e-9 and y[-1] > 4.2
    c.path([at(a, b) for a, b in zip(x, y)], color="accent", width=2.0, dash="dashed")
    c.text(at(0.03, 4.6), STRUT + "the clear liquid appears", pos="right", gap=2)
    c.text(at(0.97, 6.4), STRUT + "a sketch, not a measurement", pos="left", color="mutedtext", gap=0)
