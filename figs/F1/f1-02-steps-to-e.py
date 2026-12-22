"""F1, Chapter 2, fig:lgs-steps-to-e. Growth at 100 % per day, with the speed corrected 1, 2 and 4 times, and without a break."""

import math

from _f1_02 import BLUE, BROWN, GREEN, RED

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-02-steps-to-e", size=(FULL, 3.1), kind="graph",
        alt="Four lines rise from 1 at the start of a day. With one step the line is straight and ends at 2. With two steps it has one "
            "corner and ends at 2.25. With four steps it ends at 2.44. The smooth curve without a break ends at 2.718, the number e.")
def steps_to_e(c):
    f = ph.Frame(c, (0, 1), (0.9, 2.8), box=(0, 0, 14.5, 10.2))
    f.axes("t", "", r"\mathrm{d}", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(1, 1.5, 2, 2.5), over=0.3)
    c.text((0.3, 10.2), "amount", pos="right", gap=0)
    for n, colour, words in ((1, BLUE, "one step: 2"), (2, BROWN, "two steps: 2.25"), (4, RED, "four steps: 2.44")):
        points = [f(i / n, (1 + 1 / n) ** i) for i in range(n + 1)]
        c.path(points, color=colour, width=1.4)
        c.points(points[1:], color=colour, r=2.4)
        c.text(f(1, (1 + 1 / n) ** n), words, pos="right", gap=8, color=colour)
    assert round(1.25 ** 4, 2) == 2.44
    c.curve(f.fn(math.exp, 0, 1, n=160), color=GREEN, width=2.0)
    c.points([f(1, math.e)], color=GREEN, r=2.8)
    c.text(f(1, math.e), "without a break: 2.718", pos="right", gap=8, color=GREEN)
