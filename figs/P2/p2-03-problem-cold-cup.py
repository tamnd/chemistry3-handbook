"""P2, Chapter 3, fig:hea-problem-cold-cup. Simulated readings of a cup in which potassium nitrate dissolves, each 30 s.

The rule: the salt dissolves with a rate constant k, the cup takes heat from the room in proportion to the difference of
temperature. The curve is the exact solution of the balance, and each reading has a scatter from a fixed seed.
"""

import math
import random

from _p2_03 import SYSTEM, dh

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DH = dh({"KNO3(cr)": 1}, {"K+(aq)": 1, "NO3-(aq)": 1})
START, CP, LEAK, K = 22.0, 433.0, 0.25, 0.04           # °C, J/K, J/(K s), 1/s
N = 10.0 / 101.10                                      # mol of salt
FALL = 1000 * N * DH / CP
LAM = LEAK / CP
random.seed(3)
READ = [(t, round(START - FALL * K / (K - LAM) * (math.exp(-LAM * t) - math.exp(-K * t)) + random.gauss(0, 0.05), 1))
        for t in range(0, 421, 30)]
READ[0] = (0, START)
# the readings that the text of the problem prints
assert [y for _, y in READ] == [22.0, 16.6, 14.9, 14.6, 14.5, 14.6, 14.8, 14.8, 15.0, 15.1, 15.3, 15.3, 15.5, 15.5, 15.6]
assert (round(DH, 2), round(FALL, 1)) == (34.89, 8.0)


@figure("p2-03-problem-cold-cup", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Fifteen simulated readings of a thermometer on graph paper, from 0 to 420 seconds. They fall from 22.0 to 14.5 degrees "
            "in two minutes and then rise slowly to 15.6 degrees.")
def cold_cup(c):
    ph.plot_frame(c, 0, 420, 12, 23, x="t", y=r"\mathrm{temperature}", xunit="s", yunit=r"^\circ C", xticks=range(0, 421, 60),
                  yticks=range(12, 24))
    for t in range(30, 421, 30):
        c.segment((t, 12), (t, 23), color="light", width=0.4)
    for y in range(26, 47):
        c.segment((0, y / 2), (420, y / 2), color="light", width=0.4)
    for t, y in READ:
        c.point((t, y), color=SYSTEM, r=2.0)
