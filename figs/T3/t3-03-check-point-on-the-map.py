"""T3, Chapter 3, fig:cta-check-map. Two processes on the map, for the question."""

from _t3 import page, says, words
from _t3_03 import Paper, dot

from chb.figlib import figure


@figure("t3-03-check-point-on-the-map", size=(5.3, 2.8), kind="graph",
        alt="The same map without lines. P is a dot at an atom economy of 45 and a yield of 90 percent. Q is a square at an atom economy of 85 and a yield of 55 percent.")
def check(c):
    page(c, 5.3, 2.8)
    f = Paper(c, (3.0, 10.6), (1.3, 6.3), (20, 100), (20, 100))
    f.bottom([20, 40, 60, 80, 100], "atom economy in percent", grid=True)
    f.left([20, 40, 60, 80, 100], "yield in percent", grid=True)
    for name, a, y, mark in (("P", 45, 90, "dot"), ("Q", 85, 55, "square")):
        q = f.at(a, y)
        dot(c, q, mark, r=0.11)
        words(c, q[0] + 0.2, q[1] + 0.2, name, pos="right")
    says(c, 13.2, 0.3, "invented")
