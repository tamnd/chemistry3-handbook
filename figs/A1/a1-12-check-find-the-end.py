"""A1, Chapter 12, fig:elc-check-end. Four points of a weak acid after the sum, for the check."""

from _a1_12 import RIGHT, STRUT, W, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = ((6, 265), (8, 190), (10, 126), (12, 63))


@figure("a1-12-check-find-the-end", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four dots: about 265 at 6 mL, 190 at 8 mL, 126 at 10 mL and 63 at 12 mL. No line is drawn. The axis goes on to 18 mL.")
def find(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (4, 18), (0, 300), box=(1.6, 1.1, W - 0.6, 5.6))
    f.axes("", "", xticks=range(4, 19), yticks=range(0, 301, 50), grid=True)
    c.text((W - 0.6, 0.3), STRUT + "base added in mL", pos="left", gap=0)
    c.text((1.6, 6.1), STRUT + r"$V \cdot 10^{-\mathrm{pH}}$ in $10^{-6}$ mL", pos="right", gap=0)
    for v, y in POINTS:
        dot(c, *f(v, y), RIGHT, 0.13)
