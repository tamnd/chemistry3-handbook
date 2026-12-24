"""F7, Chapter 7, fig:apt-repair. A list with one wrong number for the nine arrows on the hydrogen atoms of ammonia."""

import numpy as np
from _f7_07 import AMMONIA, DARK, PAPER, WRONG, ammonia3, apart, dart, math, mixed, page, row, square, three

from chb.figlib import WIDE, figure


@figure("f7-07-repair-shop", size=(WIDE, 2.2), kind="molecule-3d",
        alt="Ammonia with three small arrows on each hydrogen atom. Beside it a card with the list 9, 1, 1 for E, two C3 and three sigma v, and the results 2 and a third for A1, 1 and a third for A2, 2 and two thirds for E.")
def repair(c):
    page(c, WIDE, 2.2)
    v = (22, 52, 1.42, (2.3, 2.95))
    more = []
    for t in (0, 120, 240):
        p = np.array((0.9377 * math.cos(math.radians(t)), 0.9377 * math.sin(math.radians(t)), -0.3816))
        for way in np.eye(3):
            more += dart(c, v, p + 0.27 * way, p + 0.78 * way, DARK, 1.6, lift=0.3)
    ammonia3(c, v, more)
    square(c, (5.0, 0.5), (10.6, 5.1), color=DARK, fill=PAPER, width=1.1)
    three(c, 6.4, 4.1, (9, 1, 1), cell=(1.1, 0.7), size="large")
    c.segment((5.3, 3.1), (10.3, 3.1), color="muted", width=0.7)
    for k, (r, n) in enumerate(zip(AMMONIA, apart("C3v", (9, 1, 1)), strict=True)):
        x = 6.1 + 1.75 * k
        c.label((x, 2.5), row(r), pos="center")
        c.label((x, 1.5), mixed(n), pos="center", size="large", color=WRONG)
        assert n.denominator == 3
