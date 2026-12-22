"""F2, Chapter 8, fig:dis-problem-curve. A curve with two steps, invented for a problem: acetone and water."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def t(v):
    """The temperature of the vapour after v mL: a first step at 56 degrees, a climb round 46 mL, a second step at 100."""
    return 56.5 + 0.02 * v + (100 - 57.6) / (1 + math.exp(-(v - 47) / 1.9))


assert t(30) < 57.3 and 99 < t(60) < 101


@figure("f2-08-problem-curve", size=(WIDE, 2.4), kind="graph",
        alt="A curve of temperature against millilitres collected. It runs flat near 57 degrees up to 40 millilitres, climbs between 40 and 54 and is flat again near 100 degrees up to 80 millilitres.")
def curve(c):
    f = ph.Frame(c, (0, 86), (45, 107), box=(0, 0, 8.4, 4.2))
    f.axes("", "", "", "", xticks=range(0, 81, 10), yticks=(50, 60, 70, 80, 90, 100), xticklabels=[str(i) for i in range(0, 81, 10)], yticklabels=("50", "60", "70", "80", "90", "100"))
    c.text(f(0, 107) + (0.2, 0.25), "vapour at the arm, °C", pos="right")
    c.text(f(86, 45) + (0, -0.75), "collected, mL", pos="left")
    c.curve([f(v / 2, t(v / 2)) for v in range(2, 161)], color="series1", width=1.5)
