"""S14, Chapter 4, fig:shr-data-lab-length-price. Empty axes for the nine points of the lab, with the first point."""

from _s14_04 import MARK, PRICE
from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("s14-04-data-lab-length-price", size=(WIDE, 3.3), aspect="auto", kind="graph",
        alt="Empty axes on a grid: the length from 100 to 160 pm along the bottom, and the average price from 0 to 12 eV upward. One cross "
            "stands there, at 153.6 pm and 3.43 eV, with the name C-C.")
def axes(c):
    f = ph.Frame(c, (100, 160), (0, 12), box=(0, 0, 9.0, 7.0))
    f.axes("", "", xticks=range(100, 161, 5), yticks=range(13), xticklabels=[str(t) if t % 10 == 0 else "" for t in range(100, 161, 5)])
    p = f(153.6, PRICE["C-C"])
    for s in (-1, 1):
        c.segment(p + (-0.13, -0.13 * s), p + (0.13, 0.13 * s), color=MARK, width=1.8)
    c.label(p + (0.0, 0.2), "C-C", pos="above", math=False, size="footnotesize", color=MARK)
    c.label((9.0, -0.8), "length in pm", pos="left", math=False, size="footnotesize")
    c.label((0, 7.4), "average price in eV", pos="right", math=False, size="footnotesize", gap=5)
