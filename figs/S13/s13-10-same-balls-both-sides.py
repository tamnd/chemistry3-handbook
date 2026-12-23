"""S13, Chapter 10, fig:tre-same-balls-both-sides. Hydrogen and oxygen make water: drawn, counted and written."""

from _s13 import page
from _s13_10 import heap

from chb.figlib import FULL, figure

H2 = [("H", -0.62, 0), ("H", 0.62, 0)]
O2 = [("O", -0.9, 0), ("O", 0.9, 0)]
H2O = [("H", -1.02, -0.75), ("H", 1.02, -0.75), ("O", 0, 0)]
LEFT, RIGHT = [H2, H2, O2], [H2O, H2O]


def count(side, s):
    return sum(b[0] == s for m in side for b in m)


assert (count(LEFT, "H"), count(LEFT, "O")) == (count(RIGHT, "H"), count(RIGHT, "O")) == (4, 2)


@figure("s13-10-same-balls-both-sides", size=(FULL, 1.9), kind="particles",
        alt="Left, two molecules of hydrogen and one of oxygen: four white balls and two red ones. An arrow. Right, two molecules of water: "
            "again four white balls and two red ones. Below stands the line 2 H2 plus O2 gives 2 H2O.")
def same(c):
    page(c, FULL, 1.9)
    y = 3.3
    for x, m in ((1.4, H2), (3.0, H2), (5.2, O2), (9.1, H2O), (11.3, H2O)):
        heap(c, x, y, m, r=0.42)
    c.arrow((6.6, y), (7.7, y), width=1.2)
    for x, side in ((3.1, LEFT), (10.2, RIGHT)):
        c.text((x, 2.1), rf"{count(side, 'H')} white, {count(side, 'O')} red", pos="center")
    c.label((2.2, 0.9), r"2\,\mathrm{H_2}", pos="center", size="large")
    c.label((3.9, 0.9), "+", pos="center", size="large")
    c.label((5.2, 0.9), r"\mathrm{O_2}", pos="center", size="large")
    c.arrow((6.6, 0.9), (7.7, 0.9), width=1.0)
    c.label((10.2, 0.9), r"2\,\mathrm{H_2O}", pos="center", size="large")
