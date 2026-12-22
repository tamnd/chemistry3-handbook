"""P1, Chapter 3, fig:lim-problem-bend. The mass of a solid against the phosphate that is added, simulated."""

import random

from _p1_03 import MARK

from chb.figlib import figure
from chb.figlib import physics as ph

CALCIUM = 3.00                                                          # mmol
M = 3 * 40.078 + 2 * (30.974 + 4 * 15.999)                              # g/mol, Ca3(PO4)2
STEPS = (0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6)                   # mmol of phosphate
ERROR = 3                                                               # mg
rnd = random.Random(7)
POINTS = [(p, min(CALCIUM / 3, p / 2) * M + rnd.gauss(0, ERROR)) for p in STEPS]
assert round(M, 3) == 310.174 and all(abs(m - min(CALCIUM / 3, p / 2) * M) < 9 for p, m in POINTS)


@figure("p1-03-problem-bend", size=(4.6, 2.5), kind="graph", aspect="auto",
        alt="A graph of the mass of a dry solid in milligrams against the amount of phosphate that was added, 0 to 3.6 mmol. "
            "Nine simulated points: five rise on a straight line to about 310 mg at 2.0 mmol, and four stay at that height.")
def problem_bend(c):
    ph.plot_frame(c, 0, 3.9, 0, 370, xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], yticks=[0, 100, 200, 300],
                  x="n(\\mathrm{phosphate})", xunit="mmol", y="m(\\mathrm{solid})", yunit="mg")
    c.points(POINTS, color=MARK)
    c.text((2.3, 60), "simulated", color="mutedtext", pos="right")
