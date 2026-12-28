"""M1, Chapter 11, fig:tac-pressure. The pressures of ethylene in the Nobel lecture of Karl Ziegler: 1000 to 2000 atmospheres before, and 100, 20, 5 and 1 atmosphere in the tests near the end of 1953."""

import math

from _m1_11 import ONE, TWO, mark, page, tint, words
from chb.figlib import FULL, figure


@figure("m1-11-pressure-then-and-now", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A scale of pressure from 1 to 10,000 atmospheres, each mark ten times the one before. A bar for the old plants lies at 1000 to 2000. Four points for the tests of 1953 stand at 100, 20, 5 and 1.")
def pressure_then_and_now(c):
    page(c, FULL, 2.2)
    def at(p):
        return 3.9 + 2.2 * math.log10(p)
    for k in range(5):
        c.segment((at(10**k), 1.55), (at(10**k), 4.6), color="light", width=0.8)
        words(c, at(10**k), 1.15, ("1", "10", "100", "1000", "10{,}000")[k])
    c.segment((at(1) - 0.2, 1.55), (at(1e4) + 0.2, 1.55), color="ink", width=0.9)
    words(c, at(100), 0.5, "pressure of the ethylene (atm)")
    words(c, 0.2, 3.95, "the plants before", pos="right")
    c.polygon([(at(1000), 3.75), (at(2000), 3.75), (at(2000), 4.15), (at(1000), 4.15)], fill=tint(TWO, 0.4), color=TWO, width=1.2)
    words(c, 0.2, 2.45, "the tests of 1953", pos="right")
    for p in (100, 20, 5, 1):
        mark(c, (at(p), 2.45), "circle", ONE, 0.13)
    for p, q in ((100, 20), (20, 5), (5, 1)):
        c.arrow((at(p) - 0.2, 2.45), (at(q) + 0.2, 2.45), color=ONE, width=0.8)
