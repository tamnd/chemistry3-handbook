"""B1, Chapter 7, fig:enz-error. The wrong idea that an enzyme pushes to the product, and what happens. A reaction invented for this page."""

import math

from _b1 import RIGHT, STRUT, WRONG, cross, page
from _b1_07 import graph
from chb.figlib import FULL, figure

END, HALF = 20.0, 10.0                                     # percent P at the end, seconds until the distance from it is halved


def run(t, start, end=END):
    return end + (start - end) * 0.5 ** (t / HALF)


assert round(run(60, 0), 1) == 19.7 and round(run(6, 0, END)) == 7


@figure("b1-07-error-pushes-to-product", size=(FULL, 2.6), kind="graph",
        alt="Percent of P against the time in seconds, with an enzyme. A dashed red curve rises from 0 to 100 percent and is crossed out. Two green curves "
            "begin at 0 and at 100 percent, and both come to 20 percent after about a minute.")
def draw(c):
    page(c, FULL, 2.6)
    at = graph(c, 1.4, 1.35, 11.4, 4.45, (0, 80), (0, 100), range(0, 81, 10), (0, 20, 40, 60, 80, 100), "time in seconds, with the enzyme", "P in percent")
    ts = [0.5 * k for k in range(161)]
    c.path([at(t, run(t, 0, 100)) for t in ts], color=WRONG, width=1.8, dash="dashed")
    p = at(31, run(31, 0, 100))
    cross(c, p[0], p[1], 0.3, width=2.6)
    for start in (0, 100):
        c.path([at(t, run(t, start)) for t in ts], color=RIGHT, width=2.4)
    c.text(at(38, 82), STRUT + "wrong: all of it becomes P", pos="right", color=WRONG, gap=2)
    c.text(at(19, 48), STRUT + "from pure P", pos="right", color=RIGHT, gap=3)
    c.text(at(18, 6), STRUT + "from pure S", pos="right", color=RIGHT, gap=3)
    c.text(at(79, 24), STRUT + "20 percent, from both sides", pos="above left", gap=2)
