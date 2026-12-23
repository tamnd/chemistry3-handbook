"""F1, Chapter 10, fig:wav-prob-beats. The signal of two tuning forks, drawn as its envelope."""

import math

from _f1_10 import SUM, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def height(t):
    return math.sqrt(9 + 4 + 12 * math.cos(TURN * 2.5 * t))


assert abs(height(0) - 5) < 1e-12 and abs(height(0.2) - 1) < 1e-9 and abs(height(1.6) - 5) < 1e-9


@figure("f1-10-prob-beats", size=(FULL, 2.3), kind="graph",
        alt="A band against the time from 0 to 2 s. It is widest, from minus 5 to 5, at 0, 0.4, 0.8, 1.2, 1.6 and 2 s, and narrowest, from minus 1 to 1, in "
            "the middle between them.")
def prob_beats(c):
    f = ph.Frame(c, (0, 2), (-6, 6), box=(0, 0, 13.4, 4.2))
    f.axes("t", "s", "s", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6, 1.8, 2), yticks=(-5, -3, -1, 1, 3, 5), over=(0.3, 0.3))
    n, zigzag = 880, []
    for k in range(n + 1):
        t = 2 * k / n
        zigzag.append(f(t, height(t) * (-1) ** k))
    c.curve(zigzag, color=SUM, width=0.4)
    c.view(-0.8, 14.6, -0.7, 4.9)
