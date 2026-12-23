"""S13, Chapter 10, fig:tre-problem-phosphorus-oxide. The atoms of the equation as counted balls, not as true shapes."""

from _s13 import page
from _s13_10 import heap

from chb.figlib import FULL, figure

H2O = [("O", 0, 0), ("H", -1.02, -0.75), ("H", 1.02, -0.75)]
P2O5 = [("O", -3.0, 0.9), ("O", -3.0, -0.9), ("O", 3.0, 0.9), ("O", 3.0, -0.9), ("P", -1.45, 0), ("P", 1.45, 0), ("O", 0, 0.75)]
H3PO4 = [("O", -1.55, -0.45), ("O", 1.55, -0.45), ("O", 0, 1.6), ("O", 0, -1.6), ("P", 0, 0), ("H", -2.6, -1.1), ("H", 2.6, -1.1), ("H", 1.25, 1.95)]


def count(sets, s):
    return sum(n * sum(1 for b in balls if b[0] == s) for n, balls in sets)


LEFT, RIGHT = ((1, P2O5), (3, H2O)), ((2, H3PO4),)
assert all(count(LEFT, s) == count(RIGHT, s) for s in "PH") and (count(LEFT, "O"), count(LEFT, "P"), count(LEFT, "H")) == (8, 2, 6)


@figure("s13-10-problem-phosphorus-oxide", size=(FULL, 1.5), kind="particles",
        alt="On the left one group of balls with two P and five O, and three water molecules. An arrow. On the right two equal groups, each with one P, four O and three H.")
def balls(c):
    page(c, FULL, 1.5)
    r, y = 0.34, 2.1
    heap(c, 1.65, y, P2O5, r=r, letters=True)
    c.label((3.35, y), "+", pos="center")
    for i in range(3):
        heap(c, 4.25 + 1.3 * i, y, H2O, r=r, letters=True)
    c.arrow((7.75, y), (8.65, y), color="ink", width=1.0)
    for i in range(2):
        heap(c, 9.85 + 2.35 * i, y, H3PO4, r=r, letters=True)
    c.label((1.65, 0.5), r"\mathrm{P_2O_5}", pos="center")
    c.label((5.55, 0.5), r"3\,\mathrm{H_2O}", pos="center")
    c.label((11.0, 0.5), r"2\,\mathrm{H_3PO_4}", pos="center")
