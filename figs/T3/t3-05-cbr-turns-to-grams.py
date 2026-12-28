"""T3, Chapter 5, fig:cbr-turns-to-grams. Palladium for one kilogram of product against the turns, both on scales of tens."""

from _t3 import MASS, page, says
from _t3_05 import PD, Paper, beside, dot, grams

from chb.figlib import figure


@figure("t3-05-cbr-turns-to-grams", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="A straight line that falls on scales with steps of ten. At 10 turns 71 g of palladium for one kilogram, at 100 turns 7.1 g, at 1000 turns 0.71 g, at 10,000 turns 0.071 g. Two thin lines beside it for lighter and heavier molecules.")
def grams_(c):
    page(c, 5.3, 3.3)
    p = Paper(c, (1.6, 12.6), (1.5, 7.2), (10, 100000), (0.001, 1000), True, True)
    p.left([10.0 ** k for k in range(-3, 4)], "palladium for 1 kg of product, in grams", ["0.001", "0.01", "0.1", "1", "10", "100", "1000"], grid=True)
    p.bottom([10 ** k for k in range(1, 6)], "turns", ["10", "100", "1000", "10{,}000", "100{,}000"], grid=False)
    for m, w, t in ((100, 0.8, ""), (500, 0.8, ""), (150, 1.9, "150 g for a mole")):
        c.segment(p.at(10, grams(PD, m, 10)), p.at(100000, grams(PD, m, 100000)), color=MASS, width=w, dash="solid" if m == 150 else "dashed")
    for t in (10, 100, 1000, 10000):
        q = p.at(t, grams(PD, 150, t))
        dot(c, q, "dot", MASS, 0.1)
        beside(c, (q[0] + 0.1, q[1] + 0.36), f"{grams(PD, 150, t):.2g} g", "right", 0.12)
    c.segment((8.4, 6.93), (9.2, 6.93), color=MASS, width=1.9)
    beside(c, (9.2, 6.93), "150 g for a mole", "right", 0.15)
    c.segment((8.4, 6.55), (9.2, 6.55), color=MASS, width=0.8, dash="dashed")
    beside(c, (9.2, 6.55), "100 and 500 g", "right", 0.15)
    says(c, 13.2, 7.9, "computed")
