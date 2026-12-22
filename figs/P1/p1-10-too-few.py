"""P1, Chapter 10, fig:lew-too-few. BF3 with six electrons at boron takes the lone pair of ammonia."""

import numpy as np
from _p1_10 import BAD, MARK, Dots, draw

from chb.figlib import FULL, figure

T = np.sqrt(3) / 2
BF3 = Dots([("B", 0, 0), ("F", -1, 0), ("F", 0.5, T), ("F", 0.5, -T)], {(0, k): 1 for k in (1, 2, 3)}, [0, 6, 6, 6])
NH3 = Dots([("N", 0, 0), ("H", 1, 0), ("H", 0, 1), ("H", 0, -1)], {(0, k): 1 for k in (1, 2, 3)}, [2, 0, 0, 0])
BOTH = Dots([("B", 0, 0), ("F", -1, 0), ("F", 0, 1), ("F", 0, -1), ("N", 1.1, 0), ("H", 2.1, 0), ("H", 1.1, 1), ("H", 1.1, -1)],
            {(0, 1): 1, (0, 2): 1, (0, 3): 1, (0, 4): 1, (4, 5): 1, (4, 6): 1, (4, 7): 1}, [0, 6, 6, 6, 0, 0, 0, 0])
assert BF3.electrons == 24 and BF3.around(0) == 6 and not any(BF3.charges)
assert BOTH.electrons == 32 and BOTH.full and BOTH.charges == [-1, 0, 0, 0, 1, 0, 0, 0]


@figure("p1-10-too-few", size=(FULL, 2.15), kind="structure",
        alt="Boron trifluoride: B with three single bonds and no lone pair counts six. Ammonia comes with its lone pair, and a curved "
            "arrow goes from the pair to B. After it the two are one molecule with a bond from B to N, a minus at B and a plus "
            "at N, and all counts are full.")
def few(c):
    c.fixed = 1.0
    b = draw(c, BF3, (1.3, 0), bad=(0,), angles={1: [90, 180, 270], 2: [330, 60, 150], 3: [210, 300, 30]})
    n = draw(c, NH3, (4.6, 0), angles={0: [180]})
    p, q = n[0] + (-0.33, 0.12), b[0] + (0.28, 0.08)
    c.path([(1 - t) ** 2 * p + 2 * t * (1 - t) * ((p + q) / 2 + (0, 0.7)) + t * t * q for t in np.linspace(0, 1, 25)], color=MARK, width=1.2, arrow="->")
    c.arrow((6.2, 0), (7.1, 0), width=1.4)
    draw(c, BOTH, (8.9, 0), angles={0: [45], 4: [45], 1: [90, 180, 270], 2: [0, 90, 180], 3: [180, 270, 0]})
    c.text((1.3, -1.5), "B counts six", pos="center", color=BAD)
    c.text((9.4, -1.5), "B counts eight", pos="center")
