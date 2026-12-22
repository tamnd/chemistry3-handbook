"""P2, Chapter 2, fig:sol-ans-serial-error. The answer to a problem: how the error of a row of dilutions grows when each
step has 2 percent, with the sign at random or the same each time. 4000 simulated rows test the first of the two."""

import math
import random

from _p2_02 import DYE, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

STEP, ROWS, TOP = 0.02, 4000, 25
_rnd = random.Random(1)
SPREAD = {}
for n in (1, 4, 9, 16, 25):
    ends = [math.prod(1 + _rnd.gauss(0, STEP) for _ in range(n)) for _ in range(ROWS)]
    mean = sum(ends) / ROWS
    SPREAD[n] = math.sqrt(sum((e - mean) ** 2 for e in ends) / (ROWS - 1))
    assert abs(SPREAD[n] / (STEP * math.sqrt(n)) - 1) < 0.05
assert round(100 * (1.02 ** 7 - 1), 1) == 14.9 and round(2 * math.sqrt(7), 1) == 5.3


@figure("p2-02-answer-serial-error", size=(FULL, 2.3), kind="graph",
        alt="The error in percent against the number of steps, from 0 to 25. The upper line, for the same mistake in each "
            "step, passes 15 percent at 7 steps and 22 percent at 10. The lower curve, for mistakes with a random sign, is "
            "5 percent at 7 steps and 10 percent at 25. Five simulated points lie on the lower curve.")
def serial_error(c):
    f = pl.Frame(c, (0, 26.5), (0, 24), box=(0, 0, 14.0, 5.2))
    f.axes("\\text{steps}", "\\text{error}", yunit="\\%", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 10, 20],
           xticklabels=["0", "5", "10", "15", "20", "25"], yticklabels=["0", "10", "20"])
    f.curve(lambda n: 100 * (1.02 ** n - 1), 0, 10.6, color=MARK, width=1.4)
    f.curve(lambda n: 2 * math.sqrt(n), 0, 25.8, color=DYE, width=1.4)
    for n, s in SPREAD.items():
        c.circle(f(n, 100 * s), 0.16, color="ink", width=0.5, fill=DYE)
    c.text(f(11.2, 21.5), "the same mistake each time", pos="right", gap=0, color=MARK)
    c.text(f(15.0, 5.0), "a random sign each time", pos="right", gap=0, color=DYE)
