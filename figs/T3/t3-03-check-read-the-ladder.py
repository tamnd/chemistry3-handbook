"""T3, Chapter 3, fig:cta-check-ladder. Where does this plant stand?"""

from _t3 import page, says, words
from _t3_03 import Paper, dot

from chb.figlib import figure


@figure("t3-03-check-read-the-ladder", size=(5.3, 2.8), kind="graph",
        alt="A map on two log scales, tonnes of product a year and E, without branches. Plant R is a dot at 1000 tonnes and an E of 20. Plant S is a square at 1 million tonnes and an E of 2.")
def check(c):
    page(c, 5.3, 2.8)
    f = Paper(c, (3.0, 11.4), (1.3, 6.3), (10, 1e8), (0.01, 1000), True, True)
    f.bottom([10, 1e3, 1e5, 1e7], "tonnes of product in a year", ["10", "1000", "100 000", "10 million"], grid=True)
    f.left([0.01, 0.1, 1, 10, 100, 1000], "E", ["0.01", "0.1", "1", "10", "100", "1000"], grid=True)
    for name, t, e, mark in (("R", 1e3, 20, "dot"), ("S", 1e6, 2, "square")):
        q = f.at(t, e)
        dot(c, q, mark, r=0.11)
        words(c, q[0] + 0.2, q[1] + 0.2, name, pos="right")
    says(c, 13.2, 0.3, "invented")
