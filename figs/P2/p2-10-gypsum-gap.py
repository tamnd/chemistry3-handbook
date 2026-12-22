"""P2, Chapter 10, fig:sto-gypsum-gap. What the simple law leaves out for gypsum."""

import math

from _p2_10 import MARK, bar, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K, PAIR = 10 ** -4.58, 10 ** 2.30


def gamma(i, a, b):
    """The factor of the crowd for an ion of charge two, with the formula of the report."""
    r = math.sqrt(i)
    return 10 ** (-0.5092 * 4 * r / (1 + 0.3283 * a * r) + b * i)


free = math.sqrt(K)
SIMPLE = free * 1000
for _ in range(200):
    i = 4 * free
    free = math.sqrt(K / (gamma(i, 5.0, 0.165) * gamma(i, 5.0, -0.04)))
CROWD, PAIRS = free * 1000, PAIR * K * 1000
MEASURED = 0.209 / 136.14 / 0.1 * 1000              # 0.209 g in 100 g of water, taken as 0.1 L
assert (round(SIMPLE, 1), round(CROWD, 1), round(PAIRS, 1)) == (5.1, 10.5, 5.2)
assert round(CROWD + PAIRS, 1) == 15.7 and round(MEASURED, 1) == 15.4


@figure("p2-10-gypsum-gap", size=(FULL, 2.2), kind="graph",
        alt="Four flat bars on an axis from 0 to 18 millimoles in a litre. The simple law gives 5.1. With the crowd it is "
            "10.5. With the crowd and the pairs it is 15.7, of which 5.2 are pairs. Measured are 15.4.")
def gypsum(c):
    f = pl.Frame(c, (0, 18), (0, 4), box=(6.2, 0, 22.4, 5.4))
    f.axes("\\text{dissolved}", "", xunit="\\text{mmol/L}", xticks=[0, 5, 10, 15], yticks=[])
    pale = tint(MARK, 0.65)
    for y, words, x in ((3, "simple law", SIMPLE), (2, "with the crowd", CROWD), (1, "and with pairs", CROWD), (0, "measured", MEASURED)):
        bar(c, f, 0, y + 0.2, x, y + 0.8, "#D5D9DE" if y == 0 else pale)
        c.text(f(0, y + 0.5), words, pos="left")
    bar(c, f, CROWD, 1.2, CROWD + PAIRS, 1.8, MARK)
    c.text(f(CROWD + PAIRS / 2, 1.5), "pairs", color="white")
    for y, x in ((3, SIMPLE), (2, CROWD), (1, CROWD + PAIRS), (0, MEASURED)):
        c.text(f(x, y + 0.5), f"{x:.1f}", pos="right")
