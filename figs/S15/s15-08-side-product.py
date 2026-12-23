"""S15, Chapter 8, fig:yld-side-product. Six atoms of carbon and five molecules of oxygen give two different gases."""

from _s15 import MARK, STRUT, page
from _s15_06 import group
from _s15_08 import MADE, OTHER

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

pt.conserved({"C": 6, "O2": 5}, {"CO2": 4, "CO": 2})


@figure("s15-08-side-product", size=(FULL, 1.65), kind="particles",
        alt="Left: six atoms of carbon and five molecules of oxygen. An arrow goes to two boxes. The upper box has four molecules of CO2, the wanted product. The lower box has two molecules of CO, a side product and a poisonous gas.")
def f(c):
    page(c, FULL, 1.65)
    group(c, 1.2, 2.2, "C", 6, r=0.27, cols=2, dy=0.72)
    c.label((2.45, 2.2), "+", pos="center", size="Large")
    group(c, 3.9, 2.2, "O2", 5, r=0.27, cols=2, dy=0.72)
    c.text((1.2, 0.6), STRUT + "6 C")
    c.text((3.9, 0.6), STRUT + r"5 O$_2$")
    for y, h, s, n, colour, words in ((2.95, 1.7, "CO2", 4, MADE, ("wanted:", r"4 CO$_2$")), (0.95, 1.1, "CO", 2, OTHER, ("side product:", "2 CO"))):
        c.arrow((5.5, 2.2), (6.7, y), color=MARK, width=1.5)
        c.rounded_rect(6.85, y - h / 2, 10.4, y + h / 2, 0.12, color=colour, width=1.2)
        group(c, 8.6, y, s, n, r=0.27, cols=2, dy=0.75)
        for k, t in enumerate(words):
            c.text((10.65, y + 0.2 - 0.42 * k), STRUT + t, pos="right", color=colour)
